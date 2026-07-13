import { useCallback, useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import axios from 'axios';
import LoadingStatus from './LoadingStatus';
import StoryGame from './StoryGame';
import { API_BASE_URL } from '../util.js';

function StoryLoader() {    
    const {id} = useParams();
    const navigate = useNavigate();
    const [story, setStory] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    const loadStory = useCallback(async (storyId) => {
        try {
            const response = await axios.get(`${API_BASE_URL}/stories/${storyId}/complete`);
            setStory(response.data);
            setError(null);
            setLoading(false);
        } catch (err) {
            if (err.response?.status === 404) {
                setError("Story not found. Please check the ID and try again.");
            } else{
                setError("An error occurred while loading the story. Please try again later.");
            }
        } finally{
            setLoading(false);
        }
    }, [])

    useEffect(() => {
        // This route loader intentionally fetches data when the URL id changes.
        // eslint-disable-next-line react-hooks/set-state-in-effect
        loadStory(id)
    }, [id, loadStory])



    const createNewStory = () => {
        navigate("/");

    }
    if(loading){
        return <LoadingStatus theme={"story"} />
    }
    if(error){
        return <div className='story-loader'>
            <div className='error-message'>
                <h2>Story Not Found</h2>
                <p>{error}</p>
                <button onClick={createNewStory}>Go to Story Generator</button>
            </div>
        </div>
    }
    if (story){
        return <div className="story-loader">
            {/* TODO: write the story display component here */}
            <StoryGame story={story} onNewStory={createNewStory} />
        </div>
    }
}

export default StoryLoader;
