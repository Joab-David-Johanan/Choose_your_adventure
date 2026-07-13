from sqlalchemy.orm import Session
from core.config import settings

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from core.prompts import STORY_PROMPT
from models.story import Story, StoryNode
from core.models import StoryLLM, StoryNodeLLM, StoryOptionLLM


class StoryGenerator:
    # we write a class method here is because it is not going to be specific to the instance of the class
    @classmethod
    def _get_llm(cls) -> ChatOpenAI:
        """Get the LLM instance"""
        return ChatOpenAI(
            model_name=settings.OPENAI_MODEL_NAME,
            api_key=settings.OPENAI_API_KEY,
            temperature=settings.OPENAI_TEMPERATURE,
            max_tokens=settings.OPENAI_MAX_TOKENS,
        )

    @classmethod
    def generate_story(cls, db: Session, session_id: str, theme: str = "fantasy") -> Story:
        """Generate a story based on the given theme"""
        llm = cls._get_llm()

        # prompt{format_instructions}->StoryLLM->PydanticOutputParser->story_parser
        # story_parser->.partial(format_instructions=story_parser.get_format_instructions())
        story_parser = PydanticOutputParser(pydantic_object=StoryLLM)
        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", STORY_PROMPT),
                ("user", f"Generate a story with the theme: {theme}"),
            ]
        ).partial(format_instructions=story_parser.get_format_instructions())

        raw_response = llm.invoke(prompt.invoke({}))

        response_text = raw_response

        if hasattr(raw_response, "content"):
            response_text = raw_response.content

        # parsing turns the LLM response into a structured Pydantic model, which we can then use to create our database models
        story_structure = story_parser.parse(response_text)

        story_db = Story(title=story_structure.title, session_id=session_id)
        db.add(story_db)
        db.flush()

        root_node_data = story_structure.rootNode
        if isinstance(root_node_data, dict):
            root_node_data = StoryNodeLLM.model_validate(root_node_data)

        # process the LLM data to make it conform to our StoryNode database model, and add it to the database
        cls._process_story_node(db, story_db.id, root_node_data, is_root=True)

        db.commit()
        return story_db

    @classmethod
    def _process_story_node(
        cls, db: Session, story_id: int, node_data: StoryNodeLLM, is_root: bool = False
    ) -> StoryNode:
        """Converting the JSON output of the LLM into a StoryNode database model"""
        node = StoryNode(
            story_id=story_id,
            content=node_data.content if hasattr(node_data, "content") else node_data["content"],
            is_root=is_root,
            is_ending=node_data.isEnding
            if hasattr(node_data, "isEnding")
            else node_data["isEnding"],
            is_winning_ending=node_data.isWinningEnding
            if hasattr(node_data, "isWinningEnding")
            else node_data["isWinningEnding"],
            options=[],
        )
        db.add(node)
        db.flush()

        # here we process the nodes that are not ending nodes, and we recursively process their options to create the next nodes in the story
        if not node.is_ending and (hasattr(node_data, "options") and node_data.options):
            options_list = []

            for option_data in node_data.options:
                next_node = option_data.nextNode

                if isinstance(next_node, dict):
                    next_node = StoryNodeLLM.model_validate(next_node)

                child_node = cls._process_story_node(db, story_id, next_node, is_root=False)

                options_list.append({"text": option_data.text, "node_id": child_node.id})

            node.options = options_list

        db.flush()
        return node
