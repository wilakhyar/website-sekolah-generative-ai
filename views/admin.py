import streamlit as st
from auth import add_user

def render():
    # ===== CUSTOM CSS STYLING =====
    st.markdown(
        """
        <style>
        /* Import Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');
        
        /* Global Font */
        * {
            font-family: 'Poppins', sans-serif;
        }
        
        /* Background Color */
        .stApp {
            background-color: #FAF3E1;
        }
        
        /* Title Styling */
        h1 {
            color: #222222;
            text-align: center;
            font-weight: 700;
            font-size: 2.8rem !important;
            margin-bottom: 0.5rem;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }
        
        /* Subtitle */
        h2, h3 {
            color: #FF6D1F;
            font-weight: 600;
        }
        
        /* Admin Header Banner */
        .admin-banner {
            background: linear-gradient(135deg, #FF6D1F 0%, #222222 100%);
            color: white;
            padding: 2rem;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 2rem;
            box-shadow: 0 8px 25px rgba(255, 109, 31, 0.3);
        }
        
        .admin-banner h1 {
            color: white !important;
            text-shadow: none;
            margin: 0;
        }
        
        .admin-banner p {
            color: #F5E7C6;
            margin: 0.5rem 0 0 0;
            font-size: 1.1rem;
        }
        
        /* Form Container */
        div[data-testid="stForm"] {
            background: linear-gradient(135deg, #F5E7C6 0%, #FAF3E1 100%);
            padding: 2.5rem;
            border-radius: 15px;
            border: 3px solid #FF6D1F;
            box-shadow: 0 10px 30px rgba(255, 109, 31, 0.25);
            margin-top: 2rem;
        }
        
        /* Form Title Decoration */
        .form-header {
            background: #FF6D1F;
            color: white;
            padding: 1rem 1.5rem;
            border-radius: 10px;
            margin-bottom: 1.5rem;
            text-align: center;
            box-shadow: 0 4px 15px rgba(255, 109, 31, 0.3);
        }
        
        .form-header h3 {
            color: white;
            margin: 0;
            font-size: 1.3rem;
        }
        
        /* Input Fields */
        input, select, textarea {
            border: 2px solid #F5E7C6 !important;
            border-radius: 10px !important;
            background-color: white !important;
            color: #222222 !important;
            padding: 0.75rem !important;
            font-size: 1rem !important;
            transition: all 0.3s ease !important;
        }
        
        input:focus, select:focus, textarea:focus {
            border: 2px solid #FF6D1F !important;
            box-shadow: 0 0 0 0.2rem rgba(255, 109, 31, 0.25) !important;
            background-color: #FFFEF9 !important;
        }
        
        /* Labels */
        label {
            color: #222222 !important;
            font-weight: 600 !important;
            font-size: 1rem !important;
            margin-bottom: 0.5rem !important;
        }
        
        /* Submit Button */
        .stFormSubmitButton > button {
            background: linear-gradient(135deg, #FF6D1F 0%, #FF8C42 100%);
            color: white;
            border-radius: 10px;
            padding: 0.8rem 2.5rem;
            font-weight: 700;
            font-size: 1.1rem;
            border: none;
            transition: all 0.3s ease;
            width: 100%;
            box-shadow: 0 6px 20px rgba(255, 109, 31, 0.4);
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        .stFormSubmitButton > button:hover {
            background: linear-gradient(135deg, #222222 0%, #444444 100%);
            box-shadow: 0 8px 30px rgba(34, 34, 34, 0.5);
            transform: translateY(-3px);
        }
        
        /* Alert Boxes */
        .element-container div[data-baseweb="notification"] {
            border-radius: 10px;
            padding: 1rem 1.5rem;
            font-weight: 500;
        }
        
        /* Success Alert */
        .element-container div[data-baseweb="notification"][kind="success"] {
            background-color: #D4EDDA;
            border-left: 5px solid #28A745;
            color: #155724;
        }
        
        /* Warning Alert */
        .element-container div[data-baseweb="notification"][kind="warning"] {
            background-color: #FFF3CD;
            border-left: 5px solid #FF6D1F;
            color: #856404;
        }
        
        /* Error Alert */
        .element-container div[data-baseweb="notification"][kind="error"] {
            background-color: #F8D7DA;
            border-left: 5px solid #DC3545;
            color: #721C24;
        }
        
        /* Info Alert */
        .element-container div[data-baseweb="notification"][kind="info"] {
            background-color: #D1ECF1;
            border-left: 5px solid #0C5460;
            color: #0C5460;
        }
        
        /* Access Denied Box */
        .access-denied {
            background: linear-gradient(135deg, #F8D7DA 0%, #F5C6CB 100%);
            border: 3px solid #DC3545;
            border-radius: 15px;
            padding: 3rem 2rem;
            text-align: center;
            margin-top: 3rem;
            box-shadow: 0 10px 30px rgba(220, 53, 69, 0.2);
        }
        
        .access-denied-icon {
            font-size: 5rem;
            margin-bottom: 1rem;
        }
        
        .access-denied-title {
            color: #DC3545;
            font-size: 2rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }
        
        .access-denied-text {
            color: #721C24;
            font-size: 1.1rem;
        }
        
        /* Divider */
        hr {
            border: none;
            height: 2px;
            background: linear-gradient(90deg, #F5E7C6 0%, #FF6D1F 50%, #F5E7C6 100%);
            margin: 2rem 0;
        }
        
        /* Card Info */
        .info-card {
            background: white;
            border-left: 5px solid #FF6D1F;
            border-radius: 10px;
            padding: 1.5rem;
            margin-bottom: 1.5rem;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }
        
        .info-card h4 {
            color: #222222;
            margin: 0 0 0.5rem 0;
            font-size: 1.2rem;
        }
        
        .info-card p {
            color: #666;
            margin: 0;
            line-height: 1.6;
        }
        
        /* Select Box Styling */
        div[data-baseweb="select"] > div {
            border: 2px solid #F5E7C6 !important;
            border-radius: 10px !important;
            background-color: white !important;
        }
        
        div[data-baseweb="select"] > div:hover {
            border-color: #FF6D1F !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    # ================= AMBIL USER DARI SESSION =================
    user = st.session_state.get("user")

    # ================= PROTEKSI HALAMAN =================
    if user is None or user["role"] != "admin":
        st.markdown("""
        <div class="access-denied">
            <div class="access-denied-icon">🔒</div>
            <div class="access-denied-title">Akses Ditolak</div>
            <div class="access-denied-text">
                Anda tidak memiliki akses ke halaman ini.<br>
                Halaman ini hanya dapat diakses oleh Administrator.
            </div>
        </div>
        """, unsafe_allow_html=True)
        return

    # ================= UI ADMIN =================
    st.markdown("""
    <div class="admin-banner">
        <h1>🛠️ Admin Panel</h1>
        <p>Panel Kontrol Administrator - Kelola Pengguna Sistem</p>
    </div>
    """, unsafe_allow_html=True)

    # Info Cards
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="info-card">
            <h4>👤 Tambah Pengguna</h4>
            <p>Gunakan form di bawah untuk menambahkan akun pengguna baru ke sistem</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="info-card">
            <h4>🔐 Keamanan</h4>
            <p>Pastikan password yang dibuat cukup kuat dan aman</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    # Form Header
    st.markdown("""
    <div class="form-header">
        <h3>➕ Form Tambah Akun User Baru</h3>
    </div>
    """, unsafe_allow_html=True)

    with st.form("form_tambah_user", clear_on_submit=True):
        # Form Layout
        col1, col2 = st.columns(2)
        
        with col1:
            username = st.text_input(
                "👤 Username", 
                placeholder="Masukkan username",
                help="Username harus unik dan belum terdaftar"
            )
            password = st.text_input(
                "🔑 Password", 
                type="password",
                placeholder="Masukkan password",
                help="Gunakan kombinasi huruf, angka, dan simbol"
            )
        
        with col2:
            kelas = st.selectbox(
                "🎓 Kelas", 
                ["10", "11", "12"],
                help="Pilih kelas untuk pengguna"
            )
            st.markdown("<br>", unsafe_allow_html=True)
            st.info("ℹ️ Role akan otomatis diset sebagai **User**")

        st.markdown("<br>", unsafe_allow_html=True)
        submit = st.form_submit_button("✅ Tambah User")

    if submit:
        if not username or not password:
            st.warning("⚠️ Username dan password wajib diisi!")
        else:
            success = add_user(
                username=username,
                password=password,
                role="user",
                kelas=kelas
            )

            if success:
                st.success(f"✅ User **{username}** berhasil ditambahkan ke sistem!")
                st.balloons()
                st.rerun()
            else:
                st.error(f"❌ Username **{username}** sudah digunakan. Silakan pilih username lain.")

    # Footer Info
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 1rem; background-color: #F5E7C6; border-radius: 10px;'>
        <p style='margin: 0;'>🔐 <strong>Admin Panel</strong> - SMK 99 Semarang</p>
        <p style='margin: 0.5rem 0 0 0; font-size: 0.9rem;'>Kelola pengguna sistem dengan bijak dan bertanggung jawab</p>
    </div>
    """, unsafe_allow_html=True)