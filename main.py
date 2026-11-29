<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>AI Multimodal Mock Interviewer</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background-color: #090d16;
      color: #f1f5f9;
      height: 100vh;
      display: flex;
      flex-direction: column;
    }
    header {
      background-color: #111827;
      border-bottom: 1px solid #1f2937;
      padding: 14px 24px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
    }
    header h1 { font-size: 18px; color: #818cf8; font-weight: 700; }
    .header-controls { display: flex; gap: 10px; align-items: center; }
    select, button {
      padding: 8px 14px;
      border-radius: 8px;
      font-size: 14px;
      border: 1px solid #374151;
      cursor: pointer;
      font-weight: 500;
    }
    select { background-color: #1f2937; color: #f9fafb; }
    .btn-primary { background-color: #4f46e5; color: white; border: none; }
    .btn-primary:hover { background-color: #4338ca; }
    .btn-danger { background-color: #e11d48; color: white; border: none; }
    .btn-danger:hover { background-color: #be123c; }
    .btn-secondary { background-color: #1f2937; color: #e5e7eb; }
    .btn-secondary:hover { background-color: #374151; }
    .btn-listening { background-color: #f59e0b; color: #090d16; border: none; font-weight: 700; }
    .btn-success { background-color: #059669; color: white; border: none; }
    .btn-success:hover { background-color: #047857; }
    .hidden { display: none !important; }

    main {
      flex: 1;
      display: grid;
      grid-template-columns: 1fr 1fr;
      overflow: hidden;
    }
    @media (max-width: 850px) {
      main { grid-template-columns: 1fr; overflow-y: auto; }
    }

    /* Left Panel: Chat & Voice */
    .left-panel {
      display: flex;
      flex-direction: column;
      border-right: 1px solid #1f2937;
      height: calc(100vh - 61px);
    }
    #chatBox {
      flex: 1;
      overflow-y: auto;
      padding: 20px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }
    .placeholder-msg {
      color: #9ca3af;
      text-align: center;
      margin-top: 80px;
      font-size: 14px;
      line-height: 1.6;
    }
    .msg {
      padding: 12px 16px;
      border-radius: 12px;
      max-width: 85%;
      font-size: 14px;
      line-height: 1.5;
    }
    .msg-ai { background-color: #1e293b; color: #f8fafc; align-self: flex-start; border: 1px solid #334155; }
    .msg-user { background-color: #4f46e5; color: white; align-self: flex-end; }
    .msg-role { font-size: 11px; text-transform: uppercase; opacity: 0.65; font-weight: 700; margin-bottom: 4px; }
    #thinkingIndicator { font-size: 13px; color: #818cf8; padding: 0 20px 10px; }

    #controls {
      background-color: #111827;
      border-top: 1px solid #1f2937;
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    #transcriptBox {
      width: 100%;
      background-color: #090d16;
      color: #f8fafc;
      border: 1px solid #374151;
      border-radius: 8px;
      padding: 10px;
      font-size: 14px;
      resize: none;
      font-family: inherit;
    }
    #transcriptBox:focus { outline: none; border-color: #6366f1; }
    .control-buttons { display: flex; justify-content: space-between; }

    /* Right Panel: Code Editor & Scorecard */
    .right-panel {
      display: flex;
      flex-direction: column;
      height: calc(100vh - 61px);
      background-color: #0d1117;
      position: relative;
    }
    .editor-header {
      background-color: #111827;
      border-bottom: 1px solid #1f2937;
      padding: 8px 16px;
      font-size: 12px;
      color: #9ca3af;
      display: flex;
      justify-content: space-between;
    }
    #codeEditor {
      flex: 1;
      width: 100%;
      background-color: #0d1117;
      color: #e6edf3;
      border: none;
      padding: 18px;
      font-family: "Fira Code", "Cascadia Code", Consolas, monospace;
      font-size: 14px;
      line-height: 1.6;
      resize: none;
      tab-size: 4;
    }
    #codeEditor:focus { outline: none; }

    /* Scorecard Overlay */
    #scorecardContainer {
      position: absolute;
      inset: 0;
      background-color: #090d16;
      padding: 28px;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 20px;
    }
    .score-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 1px solid #1f2937;
      padding-bottom: 14px;
    }
    .badge {
      background-color: rgba(99, 102, 241, 0.2);
      color: #a5b4fc;
      border: 1px solid rgba(99, 102, 241, 0.4);
      padding: 6px 14px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 600;
    }
    .metrics-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
    .card {
      background-color: #111827;
      border: 1px solid #1f2937;
      border-radius: 10px;
      padding: 16px;
    }
    .card-label { font-size: 12px; color: #9ca3af; margin-bottom: 4px; }
    .card-val { font-size: 24px; font-weight: 700; color: #818cf8; }
    .two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
    ul { padding-left: 18px; font-size: 13px; color: #d1d5db; line-height: 1.6; }
  </style>
</head>
<body>

  <header>
    <h1>AI Multimodal Mock Interviewer</h1>
    <div class="header-controls">
      <select id="topicSelect">
        <option>Data Structures & Algorithms (Python)</option>
        <option>Backend System Design & APIs</option>
        <option>SQL & Database Optimization</option>
        <option>Object-Oriented Programming</option>
      </select>
      <button id="startBtn" class="btn-primary" onclick="startInterview()">Start Interview</button>
      <button id="endBtn" class="btn-danger hidden" onclick="endInterview()">End & Get Scorecard</button>
    </div>
  </header>

  <main>
    <!-- Left Panel -->
    <div class="left-panel">
      <div id="chatBox">
        <div class="placeholder-msg">
          Select a topic above and click <strong>Start Interview</strong>.<br/>
          Use Google Chrome or Microsoft Edge for live voice support.
        </div>
      </div>
      <div id="thinkingIndicator" class="hidden">Interviewer is thinking...</div>

      <div id="controls" class="hidden">
        <textarea id="transcriptBox" rows="2" placeholder="Click 'Speak Answer' to use your microphone, or type your explanation here..."></textarea>
        <div class="control-buttons">
          <button id="micBtn" class="btn-secondary" onclick="toggleMic()">Speak Answer</button>
          <button id="sendBtn" class="btn-success" onclick="submitTurn()">Send Response + Code</button>
        </div>
      </div>
    </div>

    <!-- Right Panel -->
    <div class="right-panel">
      <div class="editor-header">
        <span>Live Shared Code Editor (Python)</span>
        <span>Synced with Interviewer</span>
      </div>
      <textarea id="codeEditor" spellcheck="false"># Write your solution below. The interviewer can see your code live!

def solve(nums, target):
    # Your code here
    pass
</textarea>
      <div id="scorecardContainer" class="hidden"></div>
    </div>
  </main>

  <script>
    let ws;
    let recognition;
    let isListening = false;
    const audioPlayer = new Audio();
    const codeEditor = document.getElementById("codeEditor");

    // Allow Tab key indentation inside the code editor
    codeEditor.addEventListener("keydown", function(e) {
      if (e.key === "Tab") {
        e.preventDefault();
        const start = this.selectionStart;
        const end = this.selectionEnd;
        this.value = this.value.substring(0, start) + "    " + this.value.substring(end);
        this.selectionStart = this.selectionEnd = start + 4;
      }
    });

    // Browser Speech-to-Text setup
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (SpeechRecognition) {
      recognition = new SpeechRecognition();
      recognition.continuous = true;
      recognition.interimResults = true;
      recognition.lang = "en-US";
      recognition.onresult = (event) => {
        let text = "";
        for (let i = 0; i < event.results.length; i++) {
          text += event.results[i][0].transcript;
        }
        document.getElementById("transcriptBox").value = text;
      };
    }

    function addMessage(role, text) {
      const chatBox = document.getElementById("chatBox");
      const div = document.createElement("div");
      div.className = role === "ai" ? "msg msg-ai" : "msg msg-user";
      div.innerHTML = `<div class="msg-role">${role === "ai" ? "Interviewer" : "You"}</div><div>${text}</div>`;
      chatBox.appendChild(div);
      chatBox.scrollTop = chatBox.scrollHeight;
    }

    function startInterview() {
      const topic = document.getElementById("topicSelect").value;
      document.getElementById("chatBox").innerHTML = "";
      document.getElementById("scorecardContainer").classList.add("hidden");
      document.getElementById("thinkingIndicator").classList.remove("hidden");

      ws = new WebSocket(`ws://${window.location.host}/ws/interview`);
      ws.onopen = () => {
        document.getElementById("startBtn").classList.add("hidden");
        document.getElementById("endBtn").classList.remove("hidden");
        document.getElementById("controls").classList.remove("hidden");
        ws.send(JSON.stringify({ type: "start", topic }));
      };

      ws.onmessage = (event) => {
        const data = JSON.parse(event.data);
        document.getElementById("thinkingIndicator").classList.add("hidden");

        if (data.type === "ai_response") {
          addMessage("ai", data.text);
          if (data.audio) {
            audioPlayer.src = `data:audio/mp3;base64,${data.audio}`;
            audioPlayer.play().catch(err => console.warn("Audio play blocked:", err));
          }
        } else if (data.type === "report") {
          showScorecard(data.report, topic);
        } else if (data.type === "error") {
          alert("Backend Error: " + data.message);
        }
      };

      ws.onerror = () => {
        document.getElementById("thinkingIndicator").classList.add("hidden");
        alert("WebSocket connection failed. Check that uvicorn is running in VS Code.");
      };
    }

    function toggleMic() {
      if (!recognition) {
        alert("Microphone Speech-to-Text requires Chrome or Edge. You can still type your answers in the box!");
        return;
      }
      const btn = document.getElementById("micBtn");
      if (isListening) {
        recognition.stop();
        isListening = false;
        btn.innerText = "Speak Answer";
        btn.className = "btn-secondary";
      } else {
        document.getElementById("transcriptBox").value = "";
        recognition.start();
        isListening = true;
        btn.innerText = "Stop Mic";
        btn.className = "btn-listening";
      }
    }

    function submitTurn() {
      if (isListening) toggleMic();
      const transcript = document.getElementById("transcriptBox").value.trim() || "(Submitted code without speaking)";
      const code = codeEditor.value;
      addMessage("user", transcript);
      document.getElementById("thinkingIndicator").classList.remove("hidden");
      ws.send(JSON.stringify({ type: "turn", transcript, code }));
      document.getElementById("transcriptBox").value = "";
    }

    function endInterview() {
      if (isListening) toggleMic();
      document.getElementById("thinkingIndicator").classList.remove("hidden");
      ws.send(JSON.stringify({ type: "end" }));
      document.getElementById("endBtn").classList.add("hidden");
      document.getElementById("startBtn").classList.remove("hidden");
      document.getElementById("controls").classList.add("hidden");
    }

    function showScorecard(r, topic) {
      const box = document.getElementById("scorecardContainer");
      box.classList.remove("hidden");
      box.innerHTML = `
        <div class="score-header">
          <div><h2 style="font-size:20px;">Interview Scorecard</h2><p style="font-size:13px;color:#9ca3af;">${topic}</p></div>
          <span class="badge">${r.hire_recommendation}</span>
        </div>
        <div class="metrics-grid">
          <div class="card"><div class="card-label">Problem Solving</div><div class="card-val">${r.problem_solving}/10</div></div>
          <div class="card"><div class="card-label">Code & Complexity</div><div class="card-val" style="color:#34d399;">${r.code_quality_and_complexity}/10</div></div>
          <div class="card"><div class="card-label">Communication</div><div class="card-val" style="color:#fbbf24;">${r.communication}/10</div></div>
        </div>
        <div class="card">
          <div class="card-label" style="font-weight:600;color:#e5e7eb;">Time & Space Complexity Analysis</div>
          <p style="font-size:13px;color:#9ca3af;margin-top:6px;line-height:1.5;">${r.optimal_complexity_analysis}</p>
        </div>
        <div class="two-col">
          <div class="card">
            <div class="card-label" style="color:#34d399;font-weight:600;margin-bottom:8px;">Key Strengths</div>
            <ul>${r.strengths.map(s => `<li>${s}</li>`).join("")}</ul>
          </div>
          <div class="card">
            <div class="card-label" style="color:#fb7185;font-weight:600;margin-bottom:8px;">Areas to Improve</div>
            <ul>${r.areas_for_improvement.map(a => `<li>${a}</li>`).join("")}</ul>
          </div>
        </div>`;
    }
  </script>
</body>
</html>
