import streamlit as st
from ai_engine import generate_soal

def render():
    # ===== CUSTOM CSS STYLING =====
    st.markdown("""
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
    
    /* Section Headers */
    h2, h3 {
        color: #FF6D1F;
        font-weight: 600;
    }
    
    /* Class Selection Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #F5E7C6 0%, #FAF3E1 100%);
        color: #222222;
        border: 3px solid #FF6D1F;
        border-radius: 15px;
        padding: 2rem 1rem;
        font-weight: 700;
        font-size: 1.3rem;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(255, 109, 31, 0.2);
        height: 120px;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #FF6D1F 0%, #FF8C42 100%);
        color: white;
        border-color: #222222;
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(255, 109, 31, 0.4);
    }
    
    /* Generate & Answer Buttons */
    div[data-testid="column"]:last-child .stButton > button,
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #FF6D1F 0%, #FF8C42 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.8rem 2rem;
        font-weight: 700;
        font-size: 1.1rem;
        box-shadow: 0 6px 20px rgba(255, 109, 31, 0.4);
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 1px;
        height: auto;
    }
    
    div[data-testid="column"]:last-child .stButton > button:hover,
    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #222222 0%, #444444 100%);
        box-shadow: 0 8px 30px rgba(34, 34, 34, 0.5);
        transform: translateY(-3px);
    }
    
    /* Selectbox & Number Input */
    .stSelectbox > div > div,
    .stNumberInput > div > div {
        background-color: white;
        border: 2px solid #F5E7C6;
        border-radius: 10px;
        transition: all 0.3s ease;
    }
    
    .stSelectbox > div > div:hover,
    .stNumberInput > div > div:hover {
        border-color: #FF6D1F;
    }
    
    /* Labels */
    label {
        color: #222222;
        font-weight: 600;
        font-size: 1rem;
    }
    
    /* Info Box */
    .element-container div[data-baseweb="notification"][kind="info"] {
        background: linear-gradient(135deg, #F5E7C6 0%, #FAF3E1 100%);
        border-left: 5px solid #FF6D1F;
        color: #222222;
        border-radius: 10px;
        padding: 1.5rem;
        font-size: 1.1rem;
        font-weight: 500;
    }
    
    /* Divider */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, #F5E7C6 0%, #FF6D1F 50%, #F5E7C6 100%);
        margin: 2rem 0;
    }
    
    /* Card Container for Soal */
    .soal-card {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        border: 3px solid #FF6D1F;
        box-shadow: 0 8px 25px rgba(255, 109, 31, 0.2);
        margin: 1.5rem 0;
    }
    
    .soal-card h3 {
        color: #FF6D1F;
        margin-top: 0;
        font-size: 1.5rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    /* Card Container for Jawaban */
    .jawaban-card {
        background: linear-gradient(135deg, #F5E7C6 0%, #FAF3E1 100%);
        padding: 2rem;
        border-radius: 15px;
        border-left: 5px solid #28A745;
        box-shadow: 0 8px 25px rgba(40, 167, 69, 0.2);
        margin: 1.5rem 0;
    }
    
    .jawaban-card h3 {
        color: #28A745;
        margin-top: 0;
        font-size: 1.5rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    /* Settings Panel */
    .settings-panel {
        background: linear-gradient(135deg, #F5E7C6 0%, #FAF3E1 100%);
        padding: 2rem;
        border-radius: 15px;
        border: 2px solid #FF6D1F;
        margin: 1.5rem 0;
        box-shadow: 0 6px 20px rgba(255, 109, 31, 0.15);
    }
    
    .settings-title {
        background: #FF6D1F;
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 10px;
        text-align: center;
        margin: -2rem -2rem 1.5rem -2rem;
        font-size: 1.3rem;
        font-weight: 700;
        box-shadow: 0 4px 15px rgba(255, 109, 31, 0.3);
    }
    
    /* Class Selection Header */
    .class-selection-header {
        text-align: center;
        margin: 2rem 0;
        padding: 1.5rem;
        background: linear-gradient(135deg, rgba(255, 109, 31, 0.1) 0%, rgba(245, 231, 198, 0.3) 100%);
        border-radius: 12px;
        border: 2px dashed #FF6D1F;
    }
    
    .class-selection-header h2 {
        color: #FF6D1F;
        margin: 0 0 0.5rem 0;
        font-size: 1.8rem;
    }
    
    .class-selection-header p {
        color: #222222;
        margin: 0;
        font-size: 1.1rem;
    }
    
    /* Selected Class Badge */
    .selected-class {
        display: inline-block;
        background: linear-gradient(135deg, #FF6D1F 0%, #FF8C42 100%);
        color: white;
        padding: 0.6rem 1.5rem;
        border-radius: 25px;
        font-weight: 700;
        font-size: 1.1rem;
        box-shadow: 0 4px 15px rgba(255, 109, 31, 0.4);
        margin: 1rem 0;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # ===== HEADER =====
    st.markdown("# 🧠 Latihan Soal")
    st.markdown('<p style="text-align: center; color: #666; font-size: 1.1rem; margin-bottom: 2rem;">Generator Soal Matematika dengan AI</p>', unsafe_allow_html=True)
    st.markdown("<hr>", unsafe_allow_html=True)

    # ================= PILIH KELAS =================
    if "kelas_latihan" not in st.session_state:
        st.session_state.kelas_latihan = None

    # Class Selection Header
    st.markdown("""
    <div class="class-selection-header">
        <h2>📚 Pilih Kelas</h2>
        <p>Pilih tingkat kelas untuk memulai latihan soal</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        if st.button("📘 Kelas 10", key="btn_kelas_10", use_container_width=True):
            st.session_state.kelas_latihan = "10"
            st.rerun()

    with col2:
        if st.button("📗 Kelas 11", key="btn_kelas_11", use_container_width=True):
            st.session_state.kelas_latihan = "11"
            st.rerun()

    with col3:
        if st.button("📕 Kelas 12", key="btn_kelas_12", use_container_width=True):
            st.session_state.kelas_latihan = "12"
            st.rerun()

    if st.session_state.kelas_latihan is None:
        st.info("👆 Silakan pilih kelas terlebih dahulu untuk mulai berlatih")
        st.stop()

    # Show Selected Class
    st.markdown(f'<div style="text-align: center;"><span class="selected-class">✅ Kelas {st.session_state.kelas_latihan} Dipilih</span></div>', unsafe_allow_html=True)
    st.markdown("<hr>", unsafe_allow_html=True)

    # ================= MATERI SESUAI KELAS =================
    materi_map = {
        "10": [
            "Bilangan Real dan Operasi Akar",
            "Aljabar",
            "Sistem Persamaan Linear"
        ],
        "11": [
            "Matriks",
            "Transformasi Geometri"
        ],
        "12": [
            "Dimensi Tiga (Geometri Ruang)",
            "Statistika",
            "Peluang"
        ]
    }

    # Settings Panel
    st.markdown('<div class="settings-panel">', unsafe_allow_html=True)
    st.markdown('<div class="settings-title">⚙️ Pengaturan Soal</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        materi = st.selectbox(
            "📖 Pilih Materi",
            materi_map[st.session_state.kelas_latihan]
        )
        
        jumlah_soal = st.number_input(
            "🔢 Jumlah Soal",
            min_value=1,
            max_value=10,
            value=3
        )
    
    with col2:
        tingkat = st.selectbox(
            "📊 Tingkat Kesulitan",
            ["Mudah", "Sedang", "Sulit"]
        )
        
        st.markdown("<br>", unsafe_allow_html=True)
        generate_button = st.button("🎯 GENERATE SOAL", key="btn_generate", use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

    # ================= SESSION STATE =================
    if "soal" not in st.session_state:
        st.session_state.soal = None

    if "jawaban" not in st.session_state:
        st.session_state.jawaban = None

    # ================= GENERATE SOAL =================
    if generate_button:
        with st.spinner('🔄 Generating soal... Mohon tunggu...'):
            prompt = f"""
Buatkan {jumlah_soal} soal matematika
kelas {st.session_state.kelas_latihan}
materi {materi}
tingkat kesulitan {tingkat}.
ATURAN WAJIB:
- Gunakan bahasa Indonesia yang mudah dipahami siswa SMA
- Nomori soal 1, 2, 3, dst
- Jangan gunakan format \\[ \\], \\( \\), atau \\begin{{cases}}
- Jika ada sistem persamaan, tuliskan setiap persamaan di baris baru
- Gunakan LaTeX HANYA jika perlu, dengan format $$ ... $$
- Hindari simbol matematika berlebihan
- Jangan tampilkan jawaban

Tampilkan SOAL SAJA.
"""
            st.session_state.soal = generate_soal(prompt)
            st.session_state.jawaban = None  # reset jawaban
        
        st.success("✅ Soal berhasil di-generate!")
        st.balloons()

    # ================= TAMPILKAN SOAL =================
    if st.session_state.soal:
        st.markdown("<hr>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class="soal-card">
            <h3>📄 Soal Latihan</h3>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f'<div class="soal-card" style="margin-top: -1rem;">{st.session_state.soal}</div>', unsafe_allow_html=True)

        # ================= BUTTON LIHAT JAWABAN =================
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("✅ LIHAT PEMBAHASAN & JAWABAN", key="btn_jawaban", use_container_width=True):
                with st.spinner('🔄 Menyiapkan pembahasan... Mohon tunggu...'):
                    prompt_jawaban = f"""
Berikut adalah soal matematika:

{st.session_state.soal}

Sekarang tampilkan:
- Langkah penyelesaian
- Jawaban akhir
"""
                    st.session_state.jawaban = generate_soal(prompt_jawaban)
                
                st.success("✅ Pembahasan siap!")

    # ================= TAMPILKAN JAWABAN =================
    if st.session_state.jawaban:
        st.markdown("<hr>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class="jawaban-card">
            <h3>🧮 Pembahasan & Jawaban</h3>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f'<div class="jawaban-card" style="margin-top: -1rem;">{st.session_state.jawaban}</div>', unsafe_allow_html=True)
        
        # Reset Button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🔄 BUAT SOAL BARU", key="btn_reset", use_container_width=True):
                st.session_state.soal = None
                st.session_state.jawaban = None
                st.rerun()