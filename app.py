import streamlit as st
import google.generativeai as genai

# הגדרת עיצוב
st.set_page_config(page_title="רשימת קניות מאירה", page_icon="🛒")
st.markdown(f"""
    <style>
    .main {{ background-color: #f9f9f9; }}
    h1 {{ color: #1B4D3E; font-family: 'Assistant', sans-serif; }}
    .stButton>button {{ background-color: #D4AF37; color: white; border: none; }}
    </style>
""", unsafe_allow_html=True)

st.title("🛒 רשימת קניות מאירה")

# כאן את מכניסה את ה-API Key שלך מהגדרות ה-Secrets ב-Streamlit (ראי שלב 3)
api_key = st.secrets["GOOGLE_API_KEY"]
genai.configure(api_key=api_key)

user_input = st.text_area("מה קונים היום? (למשל: קוטג', מלפפון, קולה...)")

if st.button("סדר לי את הרשימה"):
    if user_input:
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(f"נתח את רשימת הקניות הבאה וסדר אותה לפי קטגוריות: {user_input}")
        st.write(response.text)
    else:
        st.warning("אנא הכניסי מוצרים לרשימה.")
