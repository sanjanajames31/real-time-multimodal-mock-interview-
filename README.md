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
```
## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   ```
   * **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   * **macOS / Linux:**
     ```bash
     source venv/bin/activate
     ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your environment variables:**
   Create a `.env` file in the root directory and add your Gemini API key:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

## Running the Application

1. **Start the Uvicorn development server:**
   ```bash
   python -m uvicorn main:app --reload
   uvicorn main:app --reload
   

2. **Open the app in your browser:**
   Navigate to `http://127.0.0.1:8000` using **Google Chrome** or **Microsoft Edge** (recommended for Web Speech API microphone support).

3. **Run your mock interview:**
   * Select an interview topic from the top dropdown and click **Start Interview**.
   * Write your solution in the live code editor on the right while explaining your thought process via **Speak Answer** or the text box.
   * Click **Send Response + Code** after each turn, and select **End & Get Scorecard** when finished to view your final evaluation.


ew topic, click Start Interview, write code in the right-hand editor, and use Speak Answer or the text box to respond. Click End & Get Scorecard when finished.
