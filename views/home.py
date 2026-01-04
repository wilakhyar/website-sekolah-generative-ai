import streamlit as st
import os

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
            font-size: 3rem !important;
            margin-bottom: 0.5rem;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }
        
        /* Subtitle Styling */
        .subtitle {
            text-align: center;
            color: #FF6D1F;
            font-size: 1.3rem;
            font-weight: 600;
            margin-bottom: 2rem;
        }
        
        /* Hero Image Container */
        div[data-testid="stImage"] img {
            height: 280px;
            width: 100%;
            object-fit: cover;
            border-radius: 15px;
            box-shadow: 0 8px 20px rgba(255, 109, 31, 0.2);
            transition: transform 0.3s ease;
        }
        
        div[data-testid="stImage"] img:hover {
            transform: scale(1.02);
        }
        
        /* Info Box Styling */
        .element-container div[data-testid="stMarkdownContainer"] div[data-testid="stMarkdown"] {
            background: linear-gradient(135deg, #F5E7C6 0%, #FAF3E1 100%);
            border-left: 5px solid #FF6D1F;
            border-radius: 12px;
            padding: 1.5rem;
            box-shadow: 0 4px 15px rgba(34, 34, 34, 0.1);
            transition: all 0.3s ease;
        }
        
        .element-container div[data-testid="stMarkdownContainer"] div[data-testid="stMarkdown"]:hover {
            transform: translateY(-5px);
            box-shadow: 0 6px 25px rgba(255, 109, 31, 0.25);
        }
        
        /* Info Box Title */
        .element-container div[data-testid="stMarkdownContainer"] p strong {
            color: #222222;
            font-size: 1.2rem;
            display: block;
            margin-bottom: 1rem;
        }
        
        /* Card Images */
        .element-container div[data-testid="stImage"]:not(:first-child) img {
            height: 200px;
            border-radius: 10px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
            margin-bottom: 1rem;
        }
        
        /* Caption Styling */
        .element-container figcaption {
            color: #222222;
            font-size: 0.9rem;
            line-height: 1.6;
            text-align: justify;
            margin-top: 0.8rem;
        }
        
        /* Divider */
        hr {
            border: none;
            height: 2px;
            background: linear-gradient(90deg, #F5E7C6 0%, #FF6D1F 50%, #F5E7C6 100%);
            margin: 2rem 0;
        }
        
        /* Button Styling (jika ada) */
        .stButton > button {
            background-color: #FF6D1F;
            color: white;
            border-radius: 8px;
            padding: 0.6rem 2rem;
            font-weight: 600;
            border: none;
            transition: all 0.3s ease;
        }
        
        .stButton > button:hover {
            background-color: #222222;
            box-shadow: 0 4px 15px rgba(255, 109, 31, 0.4);
        }
        
        /* Column Gap */
        div[data-testid="column"] {
            padding: 0 0.5rem;
        }
        
        /* Welcome Banner */
        .welcome-banner {
            background: linear-gradient(135deg, #FF6D1F 0%, #222222 100%);
            color: white;
            padding: 2rem;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 2rem;
            box-shadow: 0 8px 20px rgba(255, 109, 31, 0.3);
        }
        
        .welcome-banner h2 {
            color: white;
            margin: 0;
            font-size: 2rem;
        }
        
        .welcome-banner p {
            color: #F5E7C6;
            margin: 0.5rem 0 0 0;
            font-size: 1.1rem;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    # ===== TITLE & SUBTITLE =====
    st.markdown("# 🏫 MathEduAI")
    st.markdown('<p class="subtitle">🎓 Selamat Datang di SMK 99 Semarang - Unggul dalam Prestasi, Berkarakter dalam Aksi</p>', unsafe_allow_html=True)
    
    # ===== HERO IMAGE =====
    image_path = os.path.join("views", "asset", "homesekolah.jpg")
    if os.path.exists(image_path):
        st.image(image_path, use_container_width=True)
    
    st.markdown("<hr>", unsafe_allow_html=True)
    
    # ===== INFO CARDS =====
    st.markdown("### 📰 Berita & Informasi Terkini")
    st.write("")
    
    cols = st.columns(3, gap="medium")

    with cols[0]:
        st.markdown("**📘 Pendaftaran Murid Baru**")
        img1 = os.path.join("views", "asset", "pendaftaran.jpg")
        if os.path.exists(img1):
            st.image(img1, use_container_width=True)
        st.caption("Pendaftaran Murid Baru SMK 99 Semarang Tahun Ajaran 2025/2026 resmi dibuka. Calon peserta didik dapat melakukan pendaftaran mulai 15 Desember 2025 hingga 20 Juni 2026. Informasi lengkap serta proses pendaftaran dapat diakses melalui tautan berikut: https://pendaftaransmk992026.com. Jangan lewatkan kesempatan untuk bergabung dan meraih masa depan gemilang bersama SMK 99 Semarang.")

    with cols[1]:
        st.markdown("**🎯 Wisuda 2025/2026**")
        img2 = os.path.join("views", "asset", "wisuda.jpg")
        if os.path.exists(img2):
            st.image(img2, use_container_width=True)
        st.caption("Angkatan 2025/2026 SMK 99 Semarang telah resmi menyelesaikan masa pendidikan dan mengikuti prosesi wisuda dengan penuh khidmat. Momen ini menjadi penanda berakhirnya perjalanan belajar di bangku sekolah sekaligus awal langkah menuju masa depan yang lebih cerah. Selamat dan sukses bagi seluruh lulusan, semoga ilmu yang diperoleh menjadi bekal berharga untuk melanjutkan pendidikan, berkarier, dan berkarya bagi bangsa dan negara.")

    with cols[2]:
        st.markdown("**🏆 Raih Medali Emas!**")
        img3 = os.path.join("views", "asset", "juara.jpg")
        if os.path.exists(img3):
            st.image(img3, use_container_width=True)
        st.caption("Siswa dari SMK 99 Semarang berhasil meraih medali emas pada Olimpiade FORPAN di bidang Matematika dan Informatika. Prestasi ini menunjukkan kemampuan akademik dan kompetensi tinggi siswa dalam berpikir logis, memecahkan masalah, serta menguasai konsep matematika dan teknologi informasi secara unggul. Keberhasilan ini menjadi kebanggaan sekolah dan motivasi bagi siswa lainnya untuk terus berprestasi di tingkat regional maupun nasional.")
    
    st.markdown("<hr>", unsafe_allow_html=True)
    
    # ===== FOOTER INFO =====
    st.markdown("""
    <div style='text-align: center; color: #222222; padding: 1.5rem; background-color: #F5E7C6; border-radius: 10px; margin-top: 2rem;'>
        <p style='margin: 0; font-weight: 600; font-size: 1.1rem;'>🌟 SMK 99 Semarang - Mencetak Generasi Unggul dan Berkarakter 🌟</p>
        <p style='margin: 0.5rem 0 0 0; color: #FF6D1F;'>📍 Jl. Pendidikan No. 99, Semarang | 📞 (024) 123-4567 | 📧 info@smk99semarang.sch.id</p>
    </div>
    """, unsafe_allow_html=True)