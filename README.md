# MediaMind AI – YouTube & Podcast Summarizer

Summarize YouTube videos and podcast transcripts with Google Gemini.

## Features
Caption extraction, TXT/PDF upload, summaries, topics, 5-question quiz, chat, and Gemini function calling.

**Technologies:** Python 3.10+, Streamlit, google-genai, youtube-transcript-api, python-dotenv, pypdf (reads PDFs), pydantic (quiz format).

## Files
| File | Purpose |
|---|---|
| app.py | Screens, buttons and session state |
| youtube_handler.py | URL to video ID to captions |
| document_handler.py | TXT/PDF to text |
| ai_engine.py | Gemini calls, four tools, tool selection |
| requirements.txt | Libraries to install |
| .env.example | Template for your settings |
| .gitignore | Keeps your key out of Git |
| .streamlit/config.toml | Colours |

## Install and run (Windows)
Open a terminal inside the `media-mind-ai` folder:

    py -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    copy .env.example .env
    notepad .env
    streamlit run app.py

If PowerShell blocks `activate`, use Command Prompt.

## API key
1. Sign in at https://aistudio.google.com/apikey and create a key.
2. Paste it after `GEMINI_API_KEY=` in `.env`.

The free tier has rate limits. To change the model, edit `GEMINI_MODEL` in `.env`.

## How it works
1. You paste a URL; `extract_video_id` finds the ID.
2. `get_transcript` downloads the captions.
3. The text is saved in `st.session_state`.
4. A button calls a tool in `ai_engine.py`, which sends the instructions and transcript to Gemini.
5. The result is shown and saved, so it is not requested twice.

In chat, Gemini first picks a tool (function calling), then Python runs it. That is 2 API calls, or 1 if the result is already saved. Each question is answered on its own, so follow-ups like "explain that more" will not remember earlier messages.

## Example uses
Revising a lecture, checking what a podcast covers, testing yourself after a tutorial.

## Known limitations
- Needs captions; there is no audio transcription.
- YouTube often blocks caption requests from cloud servers, so run it locally.
- Only the first 100,000 characters are analyzed.
- Scanned PDFs are not supported.
- AI output can be wrong; check important facts.
