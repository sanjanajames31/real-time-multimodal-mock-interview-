import os
import json
import base64
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse
from dotenv import load_dotenv
from google import genai
from google.genai import types
import edge_tts

from prompts import INTERVIEWER_SYSTEM_PROMPT, RubricScore

load_dotenv()

app = FastAPI()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_ID = "gemini-3.5-flash-lite"


async def text_to_speech_base64(text: str, voice: str = "en-US-AndrewNeural") -> str:
    communicate = edge_tts.Communicate(text, voice)
    audio_bytes = bytearray()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_bytes.extend(chunk["data"])
    return base64.b64encode(bytes(audio_bytes)).decode("utf-8")


@app.get("/")
async def serve_ui():
    return FileResponse("index.html")


@app.websocket("/ws/interview")
async def interview_websocket(websocket: WebSocket):
    await websocket.accept()
    chat_history = []
    topic = "Data Structures & Algorithms (Python)"

    try:
        while True:
            raw_data = await websocket.receive_text()
            payload = json.loads(raw_data)
            msg_type = payload.get("type")

            if msg_type == "start":
                topic = payload.get("topic", topic)
                chat_history = []
                user_prompt = "Start the interview now. Greet me and ask the first question."

            elif msg_type == "turn":
                transcript = payload.get("transcript", "")
                code = payload.get("code", "")
                user_prompt = f"Candidate Answer: {transcript}\n\nCandidate Live Code:\n{code}"

            elif msg_type == "end":
                eval_prompt = "Evaluate the candidate based on the entire interview above."
                chat_history.append(types.Content(role="user", parts=[types.Part.from_text(text=eval_prompt)]))
                eval_response = client.models.generate_content(
                    model=MODEL_ID,
                    contents=chat_history,
                    config=types.GenerateContentConfig(
                        system_instruction=INTERVIEWER_SYSTEM_PROMPT.format(topic=topic),
                        response_mime_type="application/json",
                        response_schema=RubricScore,
                        temperature=0.2,
                    ),
                )
                await websocket.send_json({"type": "report", "report": json.loads(eval_response.text)})
                continue

            chat_history.append(types.Content(role="user", parts=[types.Part.from_text(text=user_prompt)]))

            response = client.models.generate_content(
                model=MODEL_ID,
                contents=chat_history,
                config=types.GenerateContentConfig(
                    system_instruction=INTERVIEWER_SYSTEM_PROMPT.format(topic=topic),
                    temperature=0.6,
                ),
            )

            ai_text = response.text.strip()
            chat_history.append(types.Content(role="model", parts=[types.Part.from_text(text=ai_text)]))
            audio_b64 = await text_to_speech_base64(ai_text)

            await websocket.send_json({"type": "ai_response", "text": ai_text, "audio": audio_b64})

    except WebSocketDisconnect:
        print("Interview session ended.")
    except Exception as e:
        await websocket.send_json({"type": "error", "message": str(e)})
