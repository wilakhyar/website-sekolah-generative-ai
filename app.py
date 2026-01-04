import streamlit as st
from auth import login

st.set_page_config(
    page_title="MathEduAI - SMK 99 Semarang",
    page_icon="🎓",
    layout="wide"
)

# ================= SESSION STATE =================
if "user" not in st.session_state:
    st.session_state.user = None

if "page" not in st.session_state:
    st.session_state.page = "login"

# ================= LOGIN PAGE =================
if st.session_state.user is None:
    # Login Page CSS
    st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');
    
    /* Global Font */
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Background */
    .stApp {
        background: linear-gradient(135deg, #FAF3E1 0%, #F5E7C6 100%);
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Container */
    .login-container {
        max-width: 480px;
        margin: 0 auto;
        padding: 2rem;
        margin-top: 8vh;
    }
    
    /* Header Card */
    .login-header {
        background: linear-gradient(135deg, #FF6D1F 0%, #222222 100%);
        color: white;
        padding: 3rem 2rem;
        border-radius: 20px 20px 0 0;
        text-align: center;
        box-shadow: 0 10px 40px rgba(255, 109, 31, 0.3);
        position: relative;
        overflow: hidden;
    }
    
    .login-header::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
        animation: pulse 4s ease-in-out infinite;
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); opacity: 0.5; }
        50% { transform: scale(1.1); opacity: 0.8; }
    }
    
    .login-icon {
        font-size: 5rem;
        margin-bottom: 1rem;
        animation: bounce 2s ease-in-out infinite;
        position: relative;
        z-index: 1;
    }
    
    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-10px); }
    }
    
    .login-header h1 {
        color: white !important;
        font-size: 2.8rem !important;
        margin: 0 0 0.5rem 0 !important;
        font-weight: 700 !important;
        text-shadow: 3px 3px 6px rgba(0,0,0,0.3);
        position: relative;
        z-index: 1;
    }
    
    .login-header p {
        color: #F5E7C6;
        font-size: 1.1rem;
        margin: 0;
        font-weight: 500;
        position: relative;
        z-index: 1;
    }
    
    /* Form Card */
    .login-form {
        background: white;
        padding: 3rem 2.5rem;
        border-radius: 0 0 20px 20px;
        border: 3px solid #FF6D1F;
        border-top: none;
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.15);
    }
    
    /* Welcome Box */
    .welcome-box {
        text-align: center;
        margin-bottom: 2rem;
        padding: 1.5rem;
        background: linear-gradient(135deg, rgba(255, 109, 31, 0.1) 0%, rgba(245, 231, 198, 0.3) 100%);
        border-radius: 12px;
        border: 2px dashed #FF6D1F;
    }
    
    .welcome-box h3 {
        color: #FF6D1F;
        font-size: 1.5rem;
        margin: 0 0 0.5rem 0;
        font-weight: 700;
    }
    
    .welcome-box p {
        color: #222222;
        margin: 0;
        font-size: 0.95rem;
        line-height: 1.5;
    }
    
    /* Input Fields */
    .stTextInput > div > div > input {
        border: 2px solid #F5E7C6 !important;
        border-radius: 12px !important;
        padding: 1rem !important;
        font-size: 1rem !important;
        background-color: #FAF3E1 !important;
        color: #222222 !important;
        transition: all 0.3s ease !important;
        font-weight: 500 !important;
    }
    
    .stTextInput > div > div > input:focus {
        border: 2px solid #FF6D1F !important;
        box-shadow: 0 0 0 0.3rem rgba(255, 109, 31, 0.2) !important;
        background-color: white !important;
        transform: translateY(-2px);
    }
    
    .stTextInput > div > div > input::placeholder {
        color: #999 !important;
    }
    
    /* Labels */
    .stTextInput > label {
        color: #222222 !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        margin-bottom: 0.5rem !important;
    }
    
    /* Login Button */
    .stButton > button {
        background: linear-gradient(135deg, #FF6D1F 0%, #FF8C42 100%);
        color: white;
        border-radius: 12px;
        padding: 1rem 2rem;
        font-weight: 700;
        font-size: 1.15rem;
        border: none;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 8px 25px rgba(255, 109, 31, 0.4);
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-top: 1.5rem;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #222222 0%, #444444 100%);
        box-shadow: 0 12px 35px rgba(34, 34, 34, 0.5);
        transform: translateY(-3px);
    }
    
    .stButton > button:active {
        transform: translateY(-1px);
        box-shadow: 0 6px 20px rgba(255, 109, 31, 0.3);
    }
    
    /* Alert Messages */
    .element-container div[data-baseweb="notification"] {
        border-radius: 10px;
        padding: 1rem 1.5rem;
        font-weight: 500;
        margin-top: 1rem;
    }
    
    .element-container div[data-baseweb="notification"][kind="error"] {
        background-color: #F8D7DA;
        border-left: 5px solid #DC3545;
        color: #721C24;
    }
    
    .element-container div[data-baseweb="notification"][kind="success"] {
        background-color: #D4EDDA;
        border-left: 5px solid #28A745;
        color: #155724;
    }
    
    /* Footer */
    .login-footer {
        text-align: center;
        margin-top: 2rem;
        color: #666;
        font-size: 0.9rem;
        padding: 1.5rem;
        background-color: rgba(255, 255, 255, 0.6);
        border-radius: 12px;
        backdrop-filter: blur(10px);
    }
    
    .login-footer p {
        margin: 0.3rem 0;
    }
    
    /* Decorative Elements */
    .decorator {
        text-align: center;
        margin: 1.5rem 0;
        color: #FF6D1F;
        font-size: 1.5rem;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="welcome-box">
        <h3>🔐 Selamat Datang!</h3>
        <p>Masuk ke akun Anda untuk mengakses materi pembelajaran,<br>latihan soal, dan fitur lainnya</p>
    </div>
    """, unsafe_allow_html=True)
    
    username = st.text_input(
        "👤 Username", 
        key="login_username", 
        placeholder="Masukkan username Anda"
    )
    
    password = st.text_input(
        "🔑 Password", 
        type="password", 
        key="login_password", 
        placeholder="Masukkan password Anda"
    )

    if st.button("🚀 MASUK"):
        if not username or not password:
            st.error("⚠️ Username dan password harus diisi!")
        else:
            user = login(username, password)
            if user:
                st.session_state.user = user
                st.session_state.page = "home"
                st.success(f"✅ Selamat datang, {user['username']}!")
                st.balloons()
                st.rerun()
            else:
                st.error("❌ Username atau password salah. Silakan coba lagi.")
    
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Footer
    st.markdown("""
    <div class="login-footer">
        <p><strong>© 2025 SMK 99 Semarang - MathEduAI Platform</strong></p>
        <p>Sistem Pembelajaran Matematika Berbasis AI</p>
        <p style='margin-top: 0.8rem; font-size: 0.85rem; color: #999;'>Powered by Streamlit 🚀</p>
    </div>
    """, unsafe_allow_html=True)

    st.stop()

# ================= SIDEBAR =================
st.sidebar.success(f"👤 {st.session_state.user['username']}")
st.sidebar.markdown("---")

if st.sidebar.button("🏠 Home"):
    st.session_state.page = "home"

if st.sidebar.button("📚 Kelas"):
    st.session_state.page = "kelas"

if st.sidebar.button("🧠 Latihan Soal"):
    st.session_state.page = "latihan_soal"

# MENU ADMIN
if st.session_state.user["role"] == "admin":
    if st.sidebar.button("🛠️ Admin"):
        st.session_state.page = "admin"

st.sidebar.markdown("---")
if st.sidebar.button("🚪 Logout"):
    st.session_state.user = None
    st.session_state.page = "login"
    st.rerun()

# ================= ROUTER =================
if st.session_state.page == "home":
    from views.home import render
    render()

elif st.session_state.page == "kelas":
    from views.kelas import render
    render()

elif st.session_state.page == "latihan_soal":
    from views.latihan_soal import render
    render()

elif st.session_state.page == "admin":
    from views.admin import render
    render()