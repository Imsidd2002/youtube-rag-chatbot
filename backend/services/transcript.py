from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled,NoTranscriptFound


# video_id = req.video_id  #"Gfr50f6ZBvo" # only the ID, not full URL

def fetch_transcript(video_id : str) -> str:
    try:
        # If you don’t care which language, this returns the “best” one
        transcript_list = YouTubeTranscriptApi().fetch(video_id, languages=["en"])
        transcript_list = transcript_list.to_raw_data()
        

        # Flatten it to plain text
        transcript = " ".join(chunk["text"] for chunk in transcript_list)
        # print(transcript)
        return transcript
    
    except TranscriptsDisabled:
        print("No captions available for this video.")
        
    except NoTranscriptFound:
        print("NO English Transciption Found") 
    except Exception as e:
        raise RuntimeError(f"Transcript fetch failed: {str(e)}")