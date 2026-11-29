# real-time-multimodal-mock-interview-/ AI Multimodal Mock Interviewer

A real-time, voice-enabled technical mock interview platform powered by **FastAPI**, **WebSockets**, **Google Gemini**, and **Microsoft Edge TTS**. Candidates can speak or type their responses while writing live code in a shared editor, receiving adaptive follow-up questions and a structured final evaluation scorecard.

## Features

- **Real-Time Voice & Chat Loop:** Bi-directional WebSocket communication (`ws://`) for low-latency conversational interviewing.
- **Multimodal Code Awareness:** The AI interviewer reads your live code editor on every turn to critique logic, edge cases, and time/space complexity.
- **Natural Voice Synthesis & Speech Recognition:** Uses `edge-tts` (`en-US-AndrewNeural`) for natural interviewer audio and the browser Web Speech API for hands-free voice answers.
- **Multi-Topic Support:** Practice across Data Structures & Algorithms (Python), Backend System Design & APIs, SQL & Database Optimization, and Object-Oriented Programming.
- **Structured Evaluation Scorecard:** Uses Gemini Structured Outputs (`Pydantic`) to generate a final hiring recommendation (`Strong Hire` to `No Hire`), 1–10 metric scores, Big-O analysis, strengths, and areas for improvement.

## Tech Stack

- **Backend:** Python, FastAPI, Uvicorn, WebSockets
- **AI & Audio:** Google GenAI SDK (`gemini-3.5-flash-lite`), `edge-tts`, Pydantic
- **Frontend:** Vanilla HTML5, CSS3, JavaScript, Web Speech API

## Project Structure

```text
├── main.py            # FastAPI server, WebSocket handler, Gemini & TTS integration
├── prompts.py         # Interviewer system prompt & Pydantic evaluation schema
├── index.html         # Split-screen UI, live code editor, voice controls & scorecard
├── requirements.txt   # Python dependencies
├── .gitignore         # Excludes .env and virtual environment files
└── .env               # Environment variables (not tracked in Git)


