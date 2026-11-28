import streamlit as st
import requests
import json
from pypdf import PdfReader

# पेज सेटिंग्ज
st.set_page_config(page_title="SAAM - MPSC Paper-1 AI", page_icon="🎓", layout="centered")

# मोबाईल सेशन मेमरी (Persistent Memory)
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {"role": "assistant", "content": "नमस्कार! मी **Saam**. तुमचा अभ्यासक्रम आणि प्लॅनिंग माझ्या लक्षात आहे. आज कोणत्या विषयाची टेस्ट घेऊ किंवा काय मदत करू?"}
    ]
if "daily_task" not in st.session_state:
    st.session_state.daily_task = "दैनिक चालू घडामोडी आणि MPSC Paper-1 सराव"
if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""
if "quiz_data" not in st.session_state:
    st.session_state.quiz_data = []
if "locked_answers" not in st.session_state:
    st.session_state.locked_answers = {}

st.title("🎓 SAAM - MPSC पेपर-१ AI मेंटर")
st.caption(f"📌 आजचे टार्गेट: {st.session_state.daily_task}")

# साइडबारमध्ये Dual-AI सेटिंग्ज (Main + Lite)
with st.sidebar:
    st.header("⚙️ Dual-AI इंजिन (Main + Lite)")
    gemini_key = st.text_input("१. Main AI (Google Gemini Key):", type="password")
    groq_key = st.text_input("२. Lite AI Backup (Groq Key):", type="password")
    st.info("एक AI व्यस्त असल्यास किंवा बंद पडल्यास ॲप आपोआप दुसऱ्या AI वर चालेल.")
    if st.button("🗑️ सर्व मेमरी रिसेट करा"):
        st.session_state.clear()
        st.rerun()

# Dual-AI फंक्शन (Main Gemini + Lite Groq Auto-Switch)
def call_dual_ai(prompt):
    sys_prompt = f"तू 'Saam' (साम) नावाचा MPSC राज्यसेवा पूर्व परीक्षा (Paper-1 सामान्य अध्ययन) तज्ज्ञ मार्गदर्शक आहेस. तू नेहमी शुद्ध मराठीत बोलतोस. युजरचा प्लॅन: {st.session_state.daily_task}"
    
    # 1. Main AI (Google Gemini)
    if gemini_key:
        try:
            url = f"https://googleapis.com{gemini_key}"
            res = requests.post(url, json={"contents": [{"parts": [{"text": sys_prompt + "\n\n" + prompt}]}]}, timeout=25)
            data = res.json()
            if "candidates" in data and len(data["candidates"]) > 0:
                return data["candidates"]["content"]["parts"]["text"]
        except Exception:
            pass

    # 2. Lite AI Backup (Groq Llama-3)
    if groq_key:
        try:
            url = "https://groq.com"
            headers = {"Authorization": f"Bearer {groq_key}", "Content-Type": "application/json"}
            payload = {
                "model": "llama-3.3-70b-versatile",
                "messages": [{"role": "system", "content": sys_prompt}, {"role": "user", "content": prompt}]
            }
            res = requests.post(url, headers=headers, json=payload, timeout=25)
            data = res.json()
            if "choices" in data and len(data["choices"]) > 0:
                return data["choices"]["message"]["content"]
        except Exception:
            pass

    return None

# मुख्य टॅब्स
tab1, tab2, tab3 = st.tabs(["📝 MPSC क्विझ (Paper-1)", "🎙️ Saam असिस्टंट", "📄 PDF वाचक"])

# --- TAB 1: MPSC QUIZ (LOCK & EXPLAIN) ---
with tab1:
    topic = st.selectbox("विषय निवडा (Syllabus नुसार):", [
        "सर्व विषय (Mixed MPSC Paper-1 + PYQ + चालू घडामोडी)",
        "दैनिक चालू घडामोडी व सामान्य ज्ञान (Daily Current Affairs & GK)",
        "महाराष्ट्राचा व भारताचा इतिहास (PYQ + संभाव्य)",
        "महाराष्ट्र, भारत व जगाचा भूगोल",
        "राज्यशास्त्र व प्रशासन (Polity & Governance)",
        "आर्थिक व सामाजिक विकास (अर्थशास्त्र)",
        "पर्यावरण, जैवविविधता व सामान्य विज्ञान",
        "माझ्या अपलोड केलेल्या PDF नोट्सवर आधारित"
    ])
    q_count = st.selectbox("प्रश्नांची संख्या निवडा:",)

    if st.button("नवीन MPSC प्रश्नसंच सुरू करा", type="primary"):
        st.session_state.locked_answers = {}
        with st.spinner(f"⏳ 'Saam' MPSC पॅटर्ननुसार {q_count} प्रश्न तयार करत आहे..."):
            extra = f"खालील नोट्सवर आधारित प्रश्न बनव:\n{st.session_state.pdf_text[:3500]}" if "PDF" in topic and st.session_state.pdf_text else ""
            prompt = f"""MPSC राज्यसेवा पूर्व परीक्षा (Paper-1) अभ्यासक्रमानुसार "{topic}" या विषयावर अचूक {q_count} कठीण आणि विधानात्मक (Statement-based / PYQ पॅटर्न) बहुपर्यायी प्रश्न मराठीत तयार कर. {extra}
            उत्तर फक्त खालील शुद्ध JSON लिस्टमध्ये दे (इतर कोणताही मजकूर लिहू नकोस):
            [{{"q": "प्रश्नाचा मजकूर", "options": ["पर्याय अ", "पर्याय ब", "पर्याय क", "पर्याय ड"], "ans": "पर्याय अ", "exp": "हा पर्याय का बरोबर आहे आणि इतर पर्याय का चुकले याचे सविस्तर MPSC संदर्भासह स्पष्टीकरण"}}]"""
            
            reply = call_dual_ai(prompt)
            if reply:
                try:
                    clean_json = reply[reply.find("["):reply.rfind("]")+1]
                    st.session_state.quiz_data = json.loads(clean_json)
                    st.rerun()
                except Exception:
                    st.error("प्रश्न तयार करताना तांत्रिक अडचण आली, कृपया पुन्हा बटण दाबा.")
            else:
                st.warning("⚠️ कृपया डाव्या बाजूच्या सेटिंग्जमध्ये (Sidebar ☰) जाऊन Gemini किंवा Groq API Key टाका!")

    # प्रश्न दाखवणे (Lock Answer & Hidden Explanation)
    if st.session_state.quiz_data:
        correct_cnt = 0
        wrong_cnt = 0
        
        for idx, item in enumerate(st.session_state.quiz_data):
            st.markdown(f"**प्रश्न {idx+1}:** {item['q']}")
            is_locked = idx in st.session_state.locked_answers
            
            # एकदा उत्तर निवडल्यावर ते लॉक होईल (disabled=True)
            selected = st.radio(
                "तुमचे उत्तर निवडा (निवडल्यावर लॉक होईल):",
                item["options"],
                key=f"radio_{idx}",
                index=item["options"].index(st.session_state.locked_answers[idx]) if is_locked else None,
                disabled=is_locked
            )
            
            if selected is not None and not is_locked:
                st.session_state.locked_answers[idx] = selected
                st.rerun()

            # उत्तर लॉक झाल्यावरच लपवलेले स्पष्टीकरण दिसेल
            if is_locked:
                user_ans = st.session_state.locked_answers[idx]
                if user_ans == item["ans"]:
                    st.success(f"✅ बरोबर उत्तर! (+२ गुण)\n\n**स्पष्टीकरण:** {item['exp']}")
                    correct_cnt += 1
                else:
                    st.error(f"❌ तुमचे उत्तर चुकले! (-०.६६ गुण निगेटिव्ह मार्किंग)\n\n**बरोबर उत्तर:** {item['ans']}\n\n**का चुकले:** {item['exp']}")
                    wrong_cnt += 1
            st.divider()

        # सर्व प्रश्न सोडवून झाल्यावर MPSC मार्किंग नुसार निकाल
        if len(st.session_state.locked_answers) == len(st.session_state.quiz_data):
            score = round((correct_cnt * 2) - (wrong_cnt * (2/3)), 2)
            total = len(st.session_state.quiz_data) * 2
            st.subheader(f"📊 तुमचा MPSC स्कोअर: {score} / {total}")
            st.write(f"बरोबर: **{correct_cnt}** (+{correct_cnt*2} गुण) | चूक: **{wrong_cnt}** (-{round(wrong_cnt*(2/3), 2)} गुण)")
            
            if st.button("🎓 Saam कडून निकालाचे विश्लेषण व मार्गदर्शन घ्या"):
                with st.spinner("Saam विश्लेषण करत आहे..."):
                    advice = call_dual_ai(f"विद्यार्थ्याने {topic} टेस्टमध्ये {total} पैकी {score} गुण मिळवले (बरोबर: {correct_cnt}, चूक: {wrong_cnt}). 'Saam' म्हणून मराठीत वैयक्तिक मार्गदर्शन कर आणि उद्या कोणता अभ्यास करावा ते सुचव.")
                    st.info(advice or "उत्तम सराव! चुकीच्या प्रश्नांचे स्पष्टीकरण पुन्हा वाचा.")

# --- TAB 2: SAAM ASSISTANT (PERSISTENT MEMORY) ---
with tab2:
    st.subheader("💬 Saam सोबत संवाद (तुमचे सर्व आदेश कायमस्वरूपी लक्षात राहतील)")
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_msg = st.chat_input("Saam ला हाक मारा किंवा उद्याचा प्लॅन सांगा...")
    if user_msg:
        st.session_state.chat_history.append({"role": "user", "content": user_msg})
        if any(w in user_msg for w in ["उद्या", "सुरू", "लक्षात", "टार्गेट"]):
            st.session_state.daily_task = user_msg
        
        history_txt = "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.chat_history[-8:]])
        with st.spinner("Saam विचार करत आहे..."):
            ai_reply = call_dual_ai(f"मागील संभाषण:\n{history_txt}\n\nनवीन संदेश: {user_msg}\n\n'Saam' म्हणून मराठीत उत्तर दे आणि जर युजरने उद्यासाठी काही आदेश दिला असेल तर तो लक्षात ठेवल्याचे सांग.") or "कृपया आधी डाव्या बाजूच्या Sidebar (☰) मध्ये जाऊन API Key टाका."
        st.session_state.chat_history.append({"role": "assistant", "content": ai_reply})
        st.rerun()

# --- TAB 3: PDF / FILE READER ---
with tab3:
    st.subheader("📄 PDF / नोट्स अपलोड करा")
    uploaded_file = st.file_uploader("तुमची अभ्यासाची PDF फाईल निवडा", type=["pdf"])
    if uploaded_file:
        reader = PdfReader(uploaded_file)
        text = ""
        for page in reader.pages[:15]:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
        st.session_state.pdf_text = text
        st.success(f"✅ PDF वाचून पूर्ण! ({len(reader.pages)} पाने). आता क्विझ टॅबमध्ये जाऊन यावर टेस्ट द्या.")
        if st.button("Saam कडून या PDF चा सारांश (Summary) समजून घ्या"):
            with st.spinner("Saam PDF वाचून सारांश काढत आहे..."):
                summary = call_dual_ai(f"खालील नोट्सचा MPSC Paper-1 च्या दृष्टीने सर्वात महत्त्वाचा सारांश मराठीत सांग:\n{text[:3500]}")
                st.write(summary)
