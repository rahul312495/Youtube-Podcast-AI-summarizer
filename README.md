# 🎙️ MediaMind AI – YouTube & Podcast Summarizer

An AI-powered content analysis application that transforms long YouTube videos and podcast transcripts into concise summaries, key insights, topic breakdowns, quizzes, and interactive question-answering experiences using Google's Gemini API.

## 📌 1. Problem Statement

People consume large amounts of information through YouTube videos and podcasts. However, watching or listening to lengthy content takes considerable time, and finding important information from these sources can be difficult.

Manually taking notes, identifying key concepts, and revisiting specific information can also be inefficient.

**MediaMind AI** addresses this problem by using Generative AI to automatically analyze video captions and podcast transcripts, helping users understand lengthy content in less time.

## 🎯 2. Project Objectives

- Automate the summarization of lengthy YouTube videos and podcast transcripts.
- Extract important concepts, topics, and key takeaways.
- Generate quizzes to help users test their understanding.
- Enable users to ask questions about the analyzed content.
- Explore how LLM APIs and AI function selection can be integrated into practical applications.
- Build an easy-to-use interface for AI-powered content analysis.

## ✨ 3. Key Features

### YouTube Video Analysis
- Accepts YouTube video URLs.
- Extracts available video captions and transcripts.
- Processes transcript content using Gemini.
- Generates structured summaries and important insights.

### Podcast Transcript Analysis
- Supports podcast transcript uploads in TXT and PDF formats.
- Extracts text from uploaded documents.
- Analyzes transcript content using Generative AI.

### AI-Powered Content Summarization
- Generates concise summaries.
- Extracts key takeaways.
- Identifies important topics and concepts.
- Organizes information into readable sections.

### Interactive Learning
- Generates quizzes based on analyzed content.
- Allows users to ask questions about the transcript.
- Provides context-aware answers using the supplied content.

### AI Tool Selection
- Uses Gemini's function-calling capabilities to identify appropriate analysis operations.
- Organizes AI tasks into separate functions for summarization, topic extraction, quiz generation, and question answering.

## 🛠️ 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| Google Gemini API | LLM-powered content analysis |
| Google Gen AI SDK | Gemini API integration |
| YouTube Transcript API | YouTube caption retrieval |
| PyPDF | PDF transcript text extraction |
| python-dotenv | Environment variable management |

## 🏗️ 5. System Architecture

The application follows a simple modular architecture.

```text
             USER
               |
               v
        STREAMLIT INTERFACE
               |
       +-------+-------+
       |               |
       v               v
  YOUTUBE URL     PODCAST UPLOAD
       |               |
       v               v
 YOUTUBE CAPTIONS   TEXT EXTRACTION
       |               |
       +-------+-------+
               |
               v
        TRANSCRIPT TEXT
               |
               v
         AI ENGINE
        (GEMINI API)
               |
       +-------+-------+
       |       |       |
       v       v       v
    SUMMARY  TOPICS  QUIZ
               |
               v
        QUESTION ANSWERING
               |
               v
        STRUCTURED RESULTS
               |
               v
        STREAMLIT OUTPUT
```

## ⚙️ 6. Application Workflow

1. The user opens the application through the Streamlit interface.
2. The user provides a YouTube video URL or uploads a podcast transcript.
3. For YouTube videos, the application retrieves available captions using the YouTube Transcript API.
4. For podcast uploads, the application extracts text from the provided TXT or PDF file.
5. The extracted transcript is passed to the AI engine.
6. The Gemini API processes the content according to the selected analysis task.
7. The application displays summaries, key insights, topics, quizzes, and answers.

## 📂 7. Project Structure

```text
media-mind-ai/
│
├── app.py                  # Main Streamlit application
├── ai_engine.py            # Gemini API and AI operations
├── youtube_handler.py      # YouTube transcript extraction
├── document_handler.py     # Podcast transcript processing
│
├── requirements.txt        # Project dependencies
├── .env.example            # Environment variable template
├── .gitignore              # Git ignored files
├── README.md               # Project documentation
│
└── screenshots/            # Application screenshots
```

*The structure above is illustrative. Keep the filenames consistent with your actual repository.*

## 🚀 8. Installation and Setup

### Prerequisites

- Python 3.10 or newer (subject to dependency compatibility).
- Git.
- Google Gemini API key.

### Step 1: Clone the Repository

```bash
git clone https://github.com/rahul312495/Youtube-Podcast-AI-summarizer.git
```

### Step 2: Navigate to the Project

```bash
cd Youtube-Podcast-AI-summarizer
```

### Step 3: Create a Virtual Environment

```bash
py -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
py -m pip install -r requirements.txt
```

### Step 5: Configure Gemini API

Get an API key from Google AI Studio:

https://aistudio.google.com/

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_supported_gemini_model
```

Replace the placeholder values with your own credentials and a model supported by your API key.

### Step 6: Run the Application

```bash
py -m streamlit run app.py
```

The application will open in your browser.

## ⚠️ 9. Current Limitations

- YouTube analysis depends on captions being available and accessible.
- Videos without accessible captions cannot be automatically transcribed by the current implementation.
- Podcast analysis currently requires a transcript file rather than direct audio transcription.
- AI responses depend on the quality and completeness of the supplied transcript.
- Gemini API usage is subject to model availability, rate limits, and quota restrictions.

## 🔮 10. Future Enhancements

- Direct podcast audio and MP3 transcription.
- Automatic podcast RSS feed processing.
- Support for additional languages.
- Transcript-based chapter and timestamp generation.
- Downloadable summaries in PDF format.
- Persistent user history and saved summaries.
- Advanced multi-step AI agent workflows.
- Improved transcript retrieval and long-document processing.

## 📚 11. Key Learning Outcomes

Through this project, I explored:

- Integrating Large Language Models into Python applications.
- Working with Google's Gemini API.
- Building interactive AI applications using Streamlit.
- Retrieving and processing YouTube transcripts.
- Extracting text from PDF and TXT documents.
- Designing modular AI processing functions.
- Using function calling for AI task selection.
- Managing API credentials through environment variables.
- Handling API errors and external service dependencies.

## 👨‍💻 12. Author

**Rahul Pawar**

B.E. – Computer Science & Design Engineering

GitHub: https://github.com/rahul312495

---

⭐ If you find this project interesting, consider giving the repository a star!

## 📸 Application Screenshot

<img width="1913" height="1117" alt="Screenshot 2026-12-31 223048" src="https://github.com/user-attachments/assets/722c9128-ece7-4072-83e1-8e88352331b9" />
