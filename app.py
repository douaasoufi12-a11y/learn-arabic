import streamlit as st

st.set_page_config(page_title="Learn Arabic - English & Arabic", page_icon="📚", layout="centered")

# CSS corrigé : force tous les textes en foncé pour une lecture parfaite
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #fdfbf7 0%, #eef6f5 100%);
    }
    header[data-testid="stHeader"] { background: transparent; }
    h1, h2, h3 { color: #0f766e !important; }
    
    /* Forcer tout le texte (questions, réponses, onglets) en foncé */
    p, span, label, div[data-testid="stMarkdownContainer"] p,
    .stRadio label p, .stTabs [data-baseweb="tab"] p {
        color: #1e293b !important;
        font-weight: 500;
    }
    
    .carte {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.08);
        margin-bottom: 15px;
        text-align: center;
    }
    .stButton > button, .stFormSubmitButton > button {
        background-color: #0f766e !important;
        color: white !important;
        border-radius: 10px;
        font-weight: bold;
        padding: 8px 20px;
    }
    .stButton > button p, .stFormSubmitButton > button p {
        color: white !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("Learn Arabic Easily 🌍📚")
st.write("Interactive lessons, videos, and level exams (English ↔ العربية)")

tab1, tab2, tab3, tab4 = st.tabs([
    "🔤 Alphabet (28 Letters)", 
    "🎬 Video Lessons", 
    "🗣️ Vocabulary (EN/AR)", 
    "📝 Level Exams"
])

# --- ONGLET 1 : LES 28 LETTRES DE L'ALPHABET ---
with tab1:
    st.subheader("Complete Arabic Alphabet & Pronunciation")
    alphabet = {
        "أ (Alif)": "Long 'A' sound (like in 'Father')",
        "ب (Ba)": "'B' sound (like in 'Book')",
        "ت (Ta)": "Soft 'T' sound (like in 'Tea')",
        "ث (Tha)": "'Th' sound (like in 'Think')",
        "ج (Jim)": "'J' sound (like in 'Jam')",
        "ح (Ha)": "Deep breathy 'H' from the throat",
        "خ (Kha)": "'Kh' sound (like 'Bach' in German)",
        "د (Dal)": "Soft 'D' sound (like in 'Door')",
        "ذ (Dhal)": "Soft 'Th' sound (like in 'This')",
        "ر (Ra)": "Rolled 'R' sound",
        "ز (Zay)": "'Z' sound (like in 'Zebra')",
        "س (Sin)": "'S' sound (like in 'Sun')",
        "ش (Shin)": "'Sh' sound (like in 'Shoe')",
        "ص (Sad)": "Heavy/emphatic 'S' sound",
        "ض (Dad)": "Heavy/emphatic 'D' sound",
        "ط (Ta - heavy)": "Heavy/emphatic 'T' sound",
        "ظ (Dha - heavy)": "Heavy/emphatic 'Th' sound",
        "ع ('Ayn)": "Deep guttural sound from the throat",
        "غ (Ghayn)": "Gargling 'Gh' sound (like French 'R')",
        "ف (Fa)": "'F' sound (like in 'Fish')",
        "ق (Qaf)": "Deep 'K' sound from the back of the throat",
        "ك (Kaf)": "'K' sound (like in 'King')",
        "ل (Lam)": "'L' sound (like in 'Lamp')",
        "م (Mim)": "'M' sound (like in 'Moon')",
        "ن (Nun)": "'N' sound (like in 'Noon')",
        "هـ (Ha - light)": "Light 'H' sound (like in 'Hat')",
        "و (Waw)": "'W' or long 'OO' sound (like in 'Moon')",
        "ي (Ya)": "'Y' or long 'EE' sound (like in 'See')"
    }
    choix = st.selectbox("Select a letter to learn:", list(alphabet.keys()))
    lettre = choix.split(" ")[0]
    
    st.markdown(f"""
        <div class="carte">
            <div style="font-size: 80px; color: #0f766e; font-weight: bold;">{lettre}</div>
            <h3>{choix}</h3>
            <p style="font-size: 18px;">{alphabet[choix]}</p>
        </div>
    """, unsafe_allow_html=True)

# --- ONGLET 2 : VIDÉOS FONCTIONNELLES ---
with tab2:
    st.subheader("Video Lessons 🎬")
    niveau_vid = st.radio("Choose video level:", ["Beginner", "Intermediate"], horizontal=True)
    
    yt = "https://www.youtube.com/watch?v="
    
    if niveau_vid == "Beginner":
        st.write("Lesson 1: Arabic Alphabet Pronunciation")
        st.video(yt + "8_60iWXl7dw")
        
        st.write("Lesson 2: Basic Arabic Greetings")
        st.video(yt + "hEApCv1bIeg")
    else:
        st.write("Lesson 3: 100 Daily Arabic Expressions")
        st.video(yt + "H-XXIzOwBns")

    st.divider()
    # Bonus : tester n'importe quel autre lien YouTube directement sur le site
    lien_perso = st.text_input("Or paste any YouTube video link here:")
    if lien_perso:
        st.video(lien_perso)

# --- ONGLET 3 : VOCABULAIRE ---
with tab3:
    st.subheader("Essential Vocabulary (English ↔ Arabic)")
    mots = [
        ("Welcome / Hello", "Marhaban", "مَرْحَبًا"),
        ("Thank you", "Shukran", "شُكْرًا"),
        ("How are you?", "Kayfa haluka?", "كَيْفَ حَالُكَ؟"),
        ("Please", "Min fadlik", "مِنْ فَضْلِكَ"),
        ("Yes / No", "Na'am / La", "نَعَمْ / لَا"),
        ("Excuse me", "Afwan", "عَفْوًا"),
        ("Goodbye", "Ma'a as-salama", "مَعَ السَّلَامَةِ")
    ]
    for en, phon, ar in mots:
        c1, c2, c3 = st.columns(3)
        c1.write(f"{en}")
        c2.write(f"{phon}")
        c3.markdown(f"<div style='text-align:right; font-size:20px; color:#0f766e;'><b>{ar}</b></div>", unsafe_allow_html=True)
        st.divider()

# --- ONGLET 4 : EXAMENS PAR NIVEAU ---
with tab4:
    st.subheader("Level Exams & Evaluation 📝")
    niveau = st.selectbox("Select your exam level:", [
        "Level 1: Beginner (مبتدئ)", 
        "Level 2: Intermediate (متوسط)", 
        "Level 3: Advanced (متقدم)"
    ])
    
    examens = {
        "Level 1: Beginner (مبتدئ)": [
            {"q": "1. How do you say 'Thank you' in Arabic? / كيف نقول 'شكراً'؟", "options": ["Marhaban (مرحباً)", "Shukran (شكراً)", "La (لا)"], "ans": "Shukran (شكراً)"},
            {"q": "2. Which letter makes the 'B' sound? / أي حرف ينطق B؟", "options": ["ت", "ب", "ث"], "ans": "ب"},
            {"q": "3. What does 'نَعَمْ' (Na'am) mean in English?", "options": ["No", "Maybe", "Yes"], "ans": "Yes"}
        ],
        "Level 2: Intermediate (متوسط)": [
            {"q": "1. Translate: 'أَنَا أَتَعَلَّمُ اللُّغَةَ العَرَبِيَّةَ'", "options": ["I am learning Arabic", "I speak English", "I love travel"], "ans": "I am learning Arabic"},
            {"q": "2. How do you ask 'Where are you from?' in Arabic?", "options": ["مَا اسْمُكَ؟", "مِنْ أَيْنَ أَنْتَ؟", "كَيْفَ حَالُكَ؟"], "ans": "مِنْ أَيْنَ أَنْتَ؟"},
            {"q": "3. What is the plural of 'كِتَاب' (Book)?", "options": ["مَكْتَب", "كُتُب", "كَاتِب"], "ans": "كُتُب"}
        ],
        "Level 3: Advanced (متقدم)": [
            {"q": "1. Which word is a verb in the past tense (الفعل الماضي)?", "options": ["يَكْتُبُ", "كَتَبَ", "اُكْتُبْ"], "ans": "كَتَبَ"},
            {"q": "2. Meaning of the proverb: 'الصَّبْرُ مِفْتَاحُ الفَرَجِ'", "options": ["Time is money", "Patience is the key to relief", "Knowledge is power"], "ans": "Patience is the key to relief"},
            {"q": "3. Choose the correct sentence (الجملة الصحيحة نحوياً):", "options": ["الطَّالِبُ مُجْتَهِدٌ", "الطَّالِبَ مُجْتَهِدٍ", "الطَّالِبِ مُجْتَهِدٌ"], "ans": "الطَّالِبُ مُجْتَهِدٌ"}
        ]
    }
    
    questions = examens[niveau]
    
    with st.form("formulaire_examen"):
        reponses_utilisateur = []
        for idx, item in enumerate(questions):
            rep = st.radio(item["q"], item["options"], key=f"{niveau}_{idx}")
            reponses_utilisateur.append(rep)
            st.write("")
            
        soumettre = st.form_submit_button("Submit Exam & See Score 🎯")
        
        if soumettre:
            score = 0
            for idx, item in enumerate(questions):
                if reponses_utilisateur[idx] == item["ans"]:
                    score += 1
            
            total = len(questions)
            st.markdown("---")
            st.subheader(f"Your Score: {score} / {total}")
            
            if score == total:
                st.success("Excellent! You passed this level with 100%! 🏆")
                st.balloons()
            elif score >= total / 2:
                st.info("Good job! Review the mistakes and try again to get 100%. 👍")
            else:
                st.warning("Keep practicing! Watch the video lessons and try again. 💪")