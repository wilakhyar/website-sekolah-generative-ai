import streamlit as st
from subjects import get_subjects, add_subject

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
            margin-bottom: 1rem;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }
        
        /* Subtitle & Headers */
        h2, h3 {
            color: #FF6D1F;
            font-weight: 600;
        }
        
        /* Expander Styling */
        div[data-testid="stExpander"] {
            background: linear-gradient(135deg, #F5E7C6 0%, #FAF3E1 100%);
            border-left: 5px solid #FF6D1F;
            border-radius: 12px;
            box-shadow: 0 4px 15px rgba(34, 34, 34, 0.1);
            margin-bottom: 1rem;
            transition: all 0.3s ease;
        }
        
        div[data-testid="stExpander"]:hover {
            transform: translateY(-3px);
            box-shadow: 0 6px 25px rgba(255, 109, 31, 0.25);
        }
        
        /* Expander Header */
        div[data-testid="stExpander"] summary {
            background-color: #F5E7C6;
            color: #222222;
            font-weight: 600;
            font-size: 1.1rem;
            padding: 1rem 1.5rem;
            border-radius: 10px;
        }
        
        div[data-testid="stExpander"] summary:hover {
            background-color: #FF6D1F;
            color: white;
        }
        
        /* Expander Content */
        div[data-testid="stExpander"] div[role="region"] {
            padding: 1.5rem;
            color: #222222;
        }
        
        /* Download Button */
        .stDownloadButton > button {
            background-color: #FF6D1F;
            color: white;
            border-radius: 8px;
            padding: 0.6rem 1.5rem;
            font-weight: 600;
            border: none;
            transition: all 0.3s ease;
            width: 100%;
        }
        
        .stDownloadButton > button:hover {
            background-color: #222222;
            box-shadow: 0 4px 15px rgba(255, 109, 31, 0.4);
            transform: translateY(-2px);
        }
        
        /* Info Box Styling */
        .element-container div[data-baseweb="notification"] {
            background-color: #F5E7C6;
            border-left: 5px solid #FF6D1F;
            color: #222222;
            border-radius: 8px;
        }
        
        /* Warning Box */
        .element-container div[data-baseweb="notification"][kind="warning"] {
            background-color: #FFF3CD;
            border-left: 5px solid #FF6D1F;
        }
        
        /* Success Box */
        .element-container div[data-baseweb="notification"][kind="success"] {
            background-color: #D4EDDA;
            border-left: 5px solid #28A745;
        }
        
        /* Error Box */
        .element-container div[data-baseweb="notification"][kind="error"] {
            background-color: #F8D7DA;
            border-left: 5px solid #DC3545;
        }
        
        /* Form Styling */
        div[data-testid="stForm"] {
            background: linear-gradient(135deg, #F5E7C6 0%, #FAF3E1 100%);
            padding: 2rem;
            border-radius: 15px;
            border: 2px solid #FF6D1F;
            box-shadow: 0 8px 20px rgba(255, 109, 31, 0.2);
        }
        
        /* Input Fields */
        input, textarea, select {
            border: 2px solid #F5E7C6 !important;
            border-radius: 8px !important;
            background-color: white !important;
            color: #222222 !important;
            transition: all 0.3s ease !important;
        }
        
        input:focus, textarea:focus, select:focus {
            border: 2px solid #FF6D1F !important;
            box-shadow: 0 0 0 0.2rem rgba(255, 109, 31, 0.25) !important;
        }
        
        /* Form Submit Button */
        .stFormSubmitButton > button {
            background-color: #FF6D1F;
            color: white;
            border-radius: 8px;
            padding: 0.7rem 2.5rem;
            font-weight: 600;
            border: none;
            transition: all 0.3s ease;
            width: 100%;
            font-size: 1.1rem;
        }
        
        .stFormSubmitButton > button:hover {
            background-color: #222222;
            box-shadow: 0 6px 20px rgba(255, 109, 31, 0.4);
            transform: translateY(-2px);
        }
        
        /* Divider */
        hr {
            border: none;
            height: 2px;
            background: linear-gradient(90deg, #F5E7C6 0%, #FF6D1F 50%, #F5E7C6 100%);
            margin: 2.5rem 0;
        }
        
        /* File Uploader */
        div[data-testid="stFileUploader"] {
            background-color: white;
            border: 2px dashed #FF6D1F;
            border-radius: 10px;
            padding: 1rem;
        }
        
        div[data-testid="stFileUploader"]:hover {
            background-color: #F5E7C6;
            border-color: #222222;
        }
        
        /* Labels */
        label {
            color: #222222;
            font-weight: 600;
            font-size: 1rem;
        }
        
        /* Card Container untuk Subject */
        .subject-card {
            background: white;
            padding: 1.5rem;
            border-radius: 10px;
            margin-bottom: 1rem;
            border-left: 4px solid #FF6D1F;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        
        /* Admin Panel Header */
        .admin-header {
            background: linear-gradient(135deg, #FF6D1F 0%, #222222 100%);
            color: white;
            padding: 1.5rem;
            border-radius: 12px;
            text-align: center;
            margin-bottom: 1.5rem;
            box-shadow: 0 6px 20px rgba(255, 109, 31, 0.3);
        }
        
        .admin-header h2 {
            color: white;
            margin: 0;
        }
        
        /* Empty State */
        .empty-state {
            text-align: center;
            padding: 3rem 1rem;
            background: linear-gradient(135deg, #F5E7C6 0%, #FAF3E1 100%);
            border-radius: 15px;
            border: 2px dashed #FF6D1F;
        }
        
        .empty-state-icon {
            font-size: 4rem;
            margin-bottom: 1rem;
        }
        
        .empty-state-text {
            color: #222222;
            font-size: 1.2rem;
            font-weight: 600;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    user = st.session_state.get("user")

    if user is None:
        st.error("🔒 Silakan login terlebih dahulu")
        st.stop()

    # ===== HEADER =====
    st.markdown("# 📚 Informasi Pelajaran")
    st.markdown(f'<p style="text-align: center; color: #FF6D1F; font-size: 1.2rem; font-weight: 600;">Selamat datang, {user["username"]}! 👋</p>', unsafe_allow_html=True)
    st.markdown("<hr>", unsafe_allow_html=True)

    subjects = get_subjects(user)

    if subjects:
        st.markdown(f'<p style="color: #222222; font-size: 1.1rem; margin-bottom: 1.5rem;">📖 <strong>Total Pelajaran:</strong> {len(subjects)} Mata Pelajaran</p>', unsafe_allow_html=True)
        
        for s in subjects:
            with st.expander(f"📘 {s['nama']} (Kelas {s['kelas']})", expanded=False):
                col1, col2 = st.columns([3, 1])
                
                with col1:
                    st.markdown(f"**👨‍🏫 Guru Pengampu:** {s['guru']}")
                    st.markdown(f"**📝 Deskripsi:**")
                    st.write(s["deskripsi"])
                
                with col2:
                    st.markdown(f"**🎓 Kelas:** {s['kelas']}")
                
                st.markdown("<hr style='margin: 1rem 0; border: 1px solid #F5E7C6;'>", unsafe_allow_html=True)
                
                if s.get("ppt"):
                    with open(s["ppt"], "rb") as file:
                        st.download_button(
                            "📥 Download Materi PPT",
                            file,
                            file_name=s["ppt"].split("/")[-1],
                            mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                            use_container_width=True
                        )
                else:
                    st.info("📂 Belum ada materi PPT untuk pelajaran ini.")
    else:
        st.markdown("""
        <div class="empty-state">
            <div class="empty-state-icon">📚</div>
            <div class="empty-state-text">Belum ada pelajaran tersedia</div>
            <p style="color: #666; margin-top: 0.5rem;">Silakan hubungi admin untuk menambahkan pelajaran</p>
        </div>
        """, unsafe_allow_html=True)

    # ================= ADMIN PANEL =================
    if user["role"] == "admin":
        st.markdown("<hr>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class="admin-header">
            <h2>⚙️ Panel Admin - Tambah Pelajaran Baru</h2>
            <p style="margin: 0.5rem 0 0 0; color: #F5E7C6;">Kelola dan tambahkan mata pelajaran untuk siswa</p>
        </div>
        """, unsafe_allow_html=True)

        with st.form("add_subject_form", clear_on_submit=True):
            col1, col2 = st.columns(2)
            
            with col1:
                nama = st.text_input("📘 Nama Pelajaran", placeholder="Contoh: Matematika")
                guru = st.text_input("👨‍🏫 Guru Pengampu", placeholder="Contoh: Budi Santoso, S.Pd")
            
            with col2:
                kelas = st.selectbox("🎓 Kelas", ["10", "11", "12"])
                ppt = st.file_uploader(
                    "📎 Upload Materi PPT (opsional)",
                    type=["ppt", "pptx"],
                    help="Format: .ppt atau .pptx"
                )
            
            deskripsi = st.text_area(
                "📝 Deskripsi Pelajaran", 
                placeholder="Jelaskan tentang mata pelajaran ini...",
                height=120
            )
            
            st.markdown("<br>", unsafe_allow_html=True)
            submit = st.form_submit_button("✅ Simpan Pelajaran")

        if submit:
            if not nama or not guru or not deskripsi:
                st.warning("⚠️ Semua field wajib diisi!")
            else:
                add_subject(nama, deskripsi, guru, kelas, ppt)
                st.success("✅ Pelajaran berhasil ditambahkan!")
                st.balloons()
                st.rerun()