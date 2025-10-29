## YouTube Video Summarizer (Streamlit + Google Gemini 2.5 Pro)

An app that fetches a YouTube video transcript and generates concise, point-wise notes (≈250 words) using Google’s Gemini 2.5 Pro. Paste a YouTube URL, get the thumbnail preview, and click to produce a structured summary.

### Features
- **Transcript fetch**: Retrieves transcript via `youtube_transcript_api` using both `youtube.com/watch?v=` and `youtu.be/` URLs.
- **AI summarization**: Uses Gemini 2.5 Pro to generate bullet-style notes capped around 250 words.
- **Streamlit UI**: Simple input for URL, video thumbnail preview, and rendered notes.

### Tech Stack
- **Streamlit** for UI
- **Google Generative AI (Gemini 2.5 Pro)** for summarization
- **youtube_transcript_api** for transcript retrieval
- **python-dotenv** for environment variables

### Prerequisites
- Python 3.8+
- A Google API key for Gemini
  - Get one from Google AI Studio: `https://makersuite.google.com/app/apikey`

### Installation
```bash
git clone https://github.com/Aarif-Mir/End-To-End-Youtube-Video-Transcribe-Summarizer-LLM-App-using-gemini-2.5-pro.git
cd End-To-End-Youtube-Video-Transcribe-Summarizer-LLM-App-using-gemini-2.5-pro
pip install -r requirements.txt
```

### Setup
Create a `.env` file in this directory with your Google API key:
```env
GOOGLE_API_KEY=your_google_api_key_here
```

### Usage
Run the Streamlit app:
```bash
streamlit run UTube_Video_summarizer.py
```

Steps in the UI:
1. Paste a YouTube video URL (supports `youtube.com/watch?v=...` and `youtu.be/...`).
2. Verify the thumbnail preview appears.
3. Click “Get Detailed Notes” to fetch the transcript and generate AI notes.
4. Read or copy the summarized points displayed.


### Notes and Limitations
- Some videos do not have transcripts (e.g., auto-captions disabled, certain languages, or restricted content).
- Very long transcripts may truncate within model limits; summaries will still be concise.
- API usage is subject to Google Generative AI quota and rate limits.

### Troubleshooting
- **No transcript found**: The video may not have captions or may be region/rights restricted.
- **Invalid URL**: Ensure it’s a standard `youtube.com/watch?v=` or `youtu.be/` link.
- **API key errors**: Confirm `.env` exists and `GOOGLE_API_KEY` is set; restart the app after changes.
- **Network/timeouts**: Check connectivity and retry.

### License
Personal learning project. Use and modify as needed.


