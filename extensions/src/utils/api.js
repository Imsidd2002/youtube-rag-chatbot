const BASE_URL = "http://127.0.0.1:8000/api";

export async function loadVideo(videoId) {
    await fetch(`${BASE_URL}/video/load`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ video_id: videoId })
    });
}

export async function askQuestion(videoId, question) {
    const res = await fetch(`${BASE_URL}/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ video_id: videoId, question })
    });
    return res.json();
}
