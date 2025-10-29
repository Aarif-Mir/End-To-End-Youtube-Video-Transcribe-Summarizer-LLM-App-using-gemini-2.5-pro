import streamlit as st
from dotenv import load_dotenv

load_dotenv()
import os
import google.generativeai as genai

from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

prompt="""You are Yotube video summarizer. You will be taking the transcript text
and summarizing the entire video and providing the important summary in points
within 250 words. Please provide the summary of the text given here:  """
def get_youtube_video_id(youtube_video_url):
    parsed = urlparse(youtube_video_url)
    if "youtube.com" in parsed.netloc:
        return parse_qs(parsed.query)["v"][0]
    elif "youtu.be" in parsed.netloc:                   # Short YouTube URL
        return parsed.path.lstrip("/")
    else:
        raise ValueError("Not a valid YouTube URL")

## getting the transcript data from yt videos
def extract_transcript_details(video_url):
    try:

        # old version
        # video_id=youtube_video_url.split("=")[1]
        
        # transcript_text=YouTubeTranscriptApi.get_transcript(video_id)

        # transcript = ""
        # for i in transcript_text:
        #     transcript += " " + i["text"]

        # return transcript
        video_ID = get_youtube_video_id(video_url)
        ytt_api = YouTubeTranscriptApi()
        transcript_text = ytt_api.fetch(video_ID)
        return " ".join([snippet.text for snippet in transcript_text])

    except Exception as e:
        raise e
    


## getting the summary based on Prompt from Google Gemini Pro
def generate_gemini_content(transcript_text,prompt):

    model=genai.GenerativeModel("models/gemini-2.5-pro")
    response=model.generate_content(prompt+transcript_text)
    return response.text

st.title("YouTube Transcript to Detailed Notes Converter")
youtube_link = st.text_input("Enter YouTube Video Link:")

if youtube_link:
    video_ID = get_youtube_video_id(youtube_link)
    print(video_ID)
    st.image(f"http://img.youtube.com/vi/{video_ID}/0.jpg", use_column_width=True)

if st.button("Get Detailed Notes"):
    transcript_text=extract_transcript_details(youtube_link)

    if transcript_text:
        summary=generate_gemini_content(transcript_text,prompt)
        st.markdown("## Detailed Notes:")
        st.write(summary)




