<!DOCTYPE html>
<html lang="mr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SAAM - MPSC Paper-1 AI Mentor</title>
    <script src="https://cloudflare.com"></script>
    <style>
        :root { --primary: #1a237e; --secondary: #0d47a1; --accent: #ff6f00; --bg: #f4f6f9; --card: #ffffff; }
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: var(--bg); margin: 0; padding: 0; color: #333; }
        header { background: var(--primary); color: white; padding: 15px; text-align: center; box-shadow: 0 2px 5px rgba(0,0,0,0.2); }
        header h1 { margin: 0; font-size: 1.35rem; }
        .status-bar { background: #283593; color: #fff; font-size: 0.78rem; padding: 6px 15px; display: flex; justify-content: space-between; }
        .container { max-width: 800px; margin: 12px auto; padding: 10px; }
        .tabs { display: flex; gap: 5px; margin-bottom: 12px; flex-wrap: wrap; }
        .tab-btn { flex: 1; padding: 10px 6px; border: none; background: #cfd8dc; cursor: pointer; font-weight: bold; border-radius: 6px; font-size: 0.85rem; }
        .tab-btn.active { background: var(--primary); color: white; }
        .card { background: var(--card); padding: 15px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); margin-bottom: 15px; }
        .hidden { display: none; }
        input[type="text"], input[type="password"], select, textarea { width: 100%; padding: 10px; margin: 6px 0 12px 0; border: 1px solid #ccc; border-radius: 6px; box-sizing: border-box; font-size: 0.95rem; }
        button.action-btn { background: var(--accent); color: white; border: none; padding: 12px 16px; border-radius: 6px; cursor: pointer; font-weight: bold; width: 100%; margin-top: 5px; font-size: 1rem; }
        button.action-btn:hover { background: #e65100; }
        .option-btn { display: block; width: 100%; text-align: left; padding: 12px; margin: 8px 0; border: 2px solid #e0e0e0; border-radius: 6px; background: #fafafa; cursor: pointer; font-size: 0.98rem; line-height: 1.4; }
        .option-btn.correct { background: #c8e6c9; border-color: #2e7d32; font-weight: bold; }
        .option-btn.wrong { background: #ffcdd2; border-color: #c62828; }
        .explanation-box { background: #fff8e1; border-left: 4px solid #ffb300; padding: 12px; margin-top: 12px; border-radius: 4px; line-height: 1.5; }
        .chat-box { height: 300px; overflow-y: auto; border: 1px solid #ddd; padding: 10px; background: #fafafa; border-radius: 6px; margin-bottom: 10px; }
        .msg { margin-bottom: 10px; padding: 9px 12px; border-radius: 8px; max-width: 85%; line-height: 1.4; font-size: 0.95rem; }
        .msg.user { background: #e3f2fd; margin-left: auto; text-align: right; }
        .msg.saam { background: #ede7f6; border-left: 3px solid var(--primary); }
        .mic-active { background: #d32f2f !important; animation: pulse 1s infinite; }
        @keyframes pulse { 0% { opacity: 1; } 50% { opacity: 0.6; } 100% { opacity: 1; } }
    </style>
</head>
<body>

<header>
    <h1>🎓 SAAM - MPSC पेपर-१ AI मेंटर</h1>
</header>
<div class="status-bar">
    <span id="ai-mode-status">AI इंजिन: Main + Lite (Ready)</span>
    <span id="memory-status">मेमरी: सक्रिय (Saved)</span>
</div>

<div class="container">
    <!-- Navigation Tabs -->
    <div class="tabs">
        <button id="btn-quiz-tab" class="tab-btn active" onclick="switchTab('quiz-tab', this)">📝 क्विझ (Paper-1)</button>
        <button id="btn-saam-tab" class="tab-btn" onclick="switchTab('saam-tab', this)">🎙️ Saam AI</button>
        <button id="btn-pdf-tab" class="tab-btn" onclick="switchTab('pdf-tab', this)">📄 PDF वाचक</button>
        <button id="btn-settings-tab" class="tab-btn" onclick="switchTab('settings-tab', this)">⚙️ सेटिंग्ज</button>
    </div>

    <!-- 1. QUIZ TAB -->
    <div id="quiz-tab" class="card">
        <h3>MPSC राज्यसेवा पेपर-१ सराव चाचणी</h3>
        
        <label><b>विषय निवडा (Syllabus नुसार):</b></label>
        <select id="topic-select">
            <option value="सर्व विषय (Mixed MPSC Paper-1 + PYQ + चालू घडामोडी)">सर्व विषय (Mixed MPSC Paper-1 + PYQ)</option>
            <option value="दैनिक चालू घडामोडी व सामान्य ज्ञान (Daily Current Affairs & GK)">दैनिक चालू घडामोडी व GK (नवीन अपडेट)</option>
            <option value="महाराष्ट्राचा व भारताचा इतिहास (PYQ + संभाव्य)">इतिहास (महाराष्ट्र व भारत)</option>
            <option value="महाराष्ट्र, भारत व जगाचा भूगोल">भूगोल (प्राकृतिक, सामाजिक, आर्थिक)</option>
            <option value="भारतीय राज्यघटना, पंचायत राज व प्रशासन">राज्यशास्त्र व प्रशासन (Polity)</option>
            <option value="आर्थिक व सामाजिक विकास (अर्थशास्त्र)">अर्थशास्त्र व सामाजिक विकास</option>
            <option value="पर्यावरण, जैवविविधता व सामान्य विज्ञान">पर्यावरण व सामान्य विज्ञान</option>
            <option value="माझ्या अपलोड केलेल्या PDF नोट्सवर आधारित">माझ्या अपलोड केलेल्या PDF नोट्सवर आधारित</option>
        </select>

        <label><b>प्रश्नांची संख्या निवडा:</b></label>
        <select id="question-count">
            <option value="5">५ प्रश्न (जलद सराव - १० गुण)</option>
            <option value="10">१० प्रश्न (मिनी टेस्ट - २० गुण)</option>
            <option value="20">२० प्रश्न (फुल प्रॅक्टिस - ४० गुण)</option>
        </select>

        <button class="action-btn" onclick="generateQuiz()">नवीन MPSC प्रश्नसंच सुरू करा</button>

        <div id="quiz-area" class="hidden" style="margin-top: 20px;">
            <div id="question-counter" style="font-weight:bold; color:var(--primary); margin-bottom:8px;"></div>
            <p id="question-text" style="font-size:1.05rem; font-weight:600; white-space: pre-line;"></p>
            <div id="options-container"></div>
            <div id="explanation-box" class="explanation-box hidden"></div>
            <button id="next-btn" class="action-btn hidden" onclick="nextQuestion()">पुढील प्रश्न ➡️</button>
        </div>

        <div id="result-area" class="hidden" style="margin-top: 20px; text-align:center;">
            <h2>📊 MPSC मार्किंग नुसार निकाल</h2>
            <p id="score-details" style="font-size:1.15rem; font-weight:bold;"></p>
            <div id="ai-guidance" class="explanation-box" style="text-align:left;"></div>
        </div>
    </div>

    <!-- 2. SAAM ASSISTANT TAB -->
    <div id="saam-tab" class="card hidden">
        <h3>🎙️ 'Saam' AI असिस्टंट (कायमस्वरूपी स्मरणशक्तीसह)</h3>
        <p style="font-size:0.85rem; color:#555;">माईक दाबून <b>"Saam"</b> म्हणा किंवा तुमचा आदेश लिहा. तुमची सर्व संभाषणे आणि उद्याचे प्लॅनिंग आपोआप सेव्ह राहते.</p>
        <div id="chat-box" class="chat-box"></div>
        <button id="mic-btn" class="action-btn" style="background:#2e7d32; margin-bottom:8px;" onclick="startVoiceRecognition()">🎤 माईक चालू करा ("Saam" बोला)</button>
        <input type="text" id="user-input" placeholder="येथे तुमचा प्रश्न किंवा उद्यासाठीचा आदेश लिहा...">
        <button class="action-btn" onclick="sendMessageToSaam()">पाठवा (Send)</button>
    </div>

    <!-- 3. PDF READER TAB -->
    <div id="pdf-tab" class="card hidden">
        <h3>📄 PDF / नोट्स अपलोड करा</h3>
        <p style="font-size:0.85rem;">कोणतीही अभ्यासाची PDF किंवा Text फाईल निवडा. 'Saam' ती वाचेल आणि त्यावर आधारित MPSC पॅटर्नचे प्रश्न तयार करेल.</p>
        <input type="file" id="pdf-file" accept=".pdf,.txt" onchange="readUploadedFile(event)">
        <div id="pdf-status" style="margin-top:8px; font-weight:bold; color:var(--secondary);"></div>
        <textarea id="pdf-preview" rows="6" placeholder="फाईलमधील मजकूर येथे दिसेल..." readonly></textarea>
        <button class="action-btn" onclick="summarizePDF()">Saam कडून या नोट्सचा सारांश (Summary) समजून घ्या</button>
    </div>

    <!-- 4. SETTINGS TAB -->
    <div id="settings-tab" class="card hidden">
        <h3>⚙️ Dual-AI इंजिन सेटिंग्ज (Main + Lite)</h3>
        <p style="font-size:0.85rem; color:#555;">ॲप कोणत्याही एका AI वर अवलंबून राहू नये म्हणून खालील दोन्ही मोफत API Keys टाका (एक बंद पडल्यास दुसरी आपोआप चालेल):</p>
        
        <label><b>१. Main AI (Google Gemini API Key):</b></label>
        <input type="password" id="gemini-key" placeholder="AIzaSy... (Google AI Studio मधून मोफत मिळवा)">
        
        <label><b>२. Lite AI Backup (Groq API Key):</b></label>
        <input type="password" id="groq-key" placeholder="gsk_... (Groq Console मधून मोफत मिळवा)">
        
        <button class="action-btn" onclick="saveSettings()">सेटिंग्ज मोबाईलमध्ये सेव्ह करा</button>
        <button class="action-btn" style="background:#c62828; margin-top:15px;" onclick="clearMemory()">सर्व जुनी मेमरी डिलीट करा</button>
    </div>
</div>

<script>
    // --- STATE & MOBILE PERSISTENT MEMORY ---
    let memory = JSON.parse(localStorage.getItem('saam_mpsc_memory')) || {
        chatHistory: [],
        dailyTasks: "दैनिक चालू घडामोडी आणि MPSC Paper-1 सराव सुरू करणे.",
        weakTopics: [],
        pdfContent: "",
        geminiKey: "",
        groqKey: ""
    };

    let currentQuiz = [];
    let currentQIndex = 0;
    let correctCount = 0;
    let wrongCount = 0;

    window.onload = () => {
        document.getElementById('gemini-key').value = memory.geminiKey || "";
        document.getElementById('groq-key').value = memory.groqKey || "";
        renderChat();
        if (memory.chatHistory.length === 0) {
            addMessageToChat('saam', `नमस्कार! मी <b>Saam</b>. तुमचा मागील अभ्यासक्रम आणि प्लॅनिंग माझ्या लक्षात आहे. आजचा टार्गेट: <i>${memory.dailyTasks}</i>. सांगा, आज कोणत्या विषयाची टेस्ट घेऊ?`);
        }
    };

    function saveMemory() {
        localStorage.setItem('saam_mpsc_memory', JSON.stringify(memory));
    }

    function saveSettings() {
        memory.geminiKey = document.getElementById('gemini-key').value.trim();
        memory.groqKey = document.getElementById('groq-key').value.trim();
        saveMemory();
