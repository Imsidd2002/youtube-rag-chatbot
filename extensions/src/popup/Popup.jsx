import { useState } from "react";
import { loadVideo, askQuestion } from "../utils/api";
import "./popup.css";

export default function Popup() {
    const [question, setQuestion] = useState("");
    const [answer, setAnswer] = useState("");
    const [loading, setLoading] = useState(false);

async function getVideoId() {
    return new Promise((resolve) => {
        chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
        if (!tabs || !tabs.length) {
            resolve(null);
            return;
        }

        const url = tabs[0].url;
        if (!url) {
            resolve(null);
            return;
        }

        try {
            const parsed = new URL(url);
            if (
            parsed.hostname.includes("youtube.com") &&
            parsed.pathname === "/watch"
            ) {
            resolve(parsed.searchParams.get("v"));
            } else {
            resolve(null);
            }
        } catch {
            resolve(null);
        }
        });
    });
}


const handleAsk = async () => {
    try {
        setLoading(true);
        setAnswer("");

        const videoId = await getVideoId();

        if (!videoId) {
        setAnswer("Please open a YouTube video page first.");
        return;
        }

        // 🔥 Always call loadVideo (backend already deduplicates)
        await loadVideo(videoId);

        const res = await askQuestion(videoId, question);
        setAnswer(res?.answer || "No answer received.");
    } catch (e) {
        console.error(e);
        setAnswer("Unexpected error.");
    } finally {
        setLoading(false);
    }
};





    return (
        <div className="popup">
        <h3>YouTube RAG</h3>

        <textarea
            placeholder="Ask about this video..."
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
        />

        <button onClick={handleAsk} disabled={loading}>
            {loading ? "Thinking..." : "Ask"}
        </button>

        {answer && <div className="answer">{answer}</div>}
        </div>
    );
}
