import { useEffect, useState } from "react";

function StoryGame({ story, onNewStory }) {
  const rootNodeId = story?.root_node?.id ?? null;
  const [currentNodeId, setCurrentNodeId] = useState(rootNodeId);

  useEffect(() => {
    // Reset to the root node when a different story is loaded.
    // eslint-disable-next-line react-hooks/set-state-in-effect
    setCurrentNodeId(rootNodeId);
  }, [rootNodeId]);

  if (!story || !currentNodeId) {
    return null;
  }

  const currentNode = story.all_nodes?.[currentNodeId];

  if (!currentNode) {
    return null;
  }

  const isEnding = currentNode.is_ending;
  const isWinningEnding = currentNode.is_winning_ending;
  const options = !isEnding && currentNode.options ? currentNode.options : [];

  const chooseOption = (optionId) => {
    setCurrentNodeId(optionId);
  };

  const restartStory = () => {
    setCurrentNodeId(rootNodeId);
  };

  return (
    <div className="story-game">
      <header className="story-header">
        <h2>{story.title}</h2>
      </header>

      <div className="story-content">
        <div className="story-node">
          <p>{currentNode.content}</p>

          {isEnding ? (
            <div className="story-ending">
              <h3>{isWinningEnding ? "Congratulations" : "The End"}</h3>
              <p className={isWinningEnding ? "winning-message" : "ending-message"}>
                {isWinningEnding
                  ? "You have reached a winning ending!"
                  : "Your adventure has ended."}
              </p>
            </div>
          ) : (
            <div className="story-options">
              <h3>What will you do?</h3>
              <div className="options-list">
                {options.map((option, index) => (
                  <button
                    key={index}
                    onClick={() => chooseOption(option.node_id)}
                    className="option-btn"
                  >
                    {option.text}
                  </button>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>

      <div className="story-controls">
        <button onClick={restartStory} className="restart-btn">
          Restart Story
        </button>

        {onNewStory && (
          <button onClick={onNewStory} className="new-story-btn">
            New Story
          </button>
        )}
      </div>
    </div>
  );
}

export default StoryGame;
