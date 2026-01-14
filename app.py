import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="Deteksi COVID-19",
    page_icon="🦠",
    layout="centered"
)

# CSS sederhana
st.markdown("""
<style>
    .main-title {
        text-align: center;
        color: #2c3e50;
        padding: 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 30px;
    }
    .symptom-box {
        background: #f8f9fa;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
        border-left: 5px solid #3498db;
    }
    .result-positive {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a52 100%);
        color: white;
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        margin: 20px 0;
        font-size: 24px;
        font-weight: bold;
    }
    .result-negative {
        background: linear-gradient(135deg, #1dd1a1 0%, #10ac84 100%);
        color: white;
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        margin: 20px 0;
        font-size: 24px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Judul Aplikasi
st.markdown('<div class="main-title"><h1>🦠 Deteksi COVID-19</h1><p>Sistem Diagnosa Berdasarkan Gejala</p></div>', unsafe_allow_html=True)

# Input Gejala
st.markdown("### 📋 Masukkan Gejala yang Dialami:")

# Input dalam bentuk radio button
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="symptom-box">', unsafe_allow_html=True)
    demam = st.radio("**Demam ≥ 37.3°C**", ["Tidak", "Ya"])
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="symptom-box">', unsafe_allow_html=True)
    batuk = st.radio("**Batuk Kering**", ["Tidak", "Ya"])
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="symptom-box">', unsafe_allow_html=True)
    sesak = st.radio("**Sesak Napas**", ["Tidak", "Ya"])
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="symptom-box">', unsafe_allow_html=True)
    penciuman = st.radio("**Hilang Penciuman/Rasa**", ["Tidak", "Ya"])
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="symptom-box">', unsafe_allow_html=True)
    lelah = st.radio("**Kelelahan Berlebihan**", ["Tidak", "Ya"])
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="symptom-box">', unsafe_allow_html=True)
    kontak = st.radio("**Kontak dengan Positif COVID**", ["Tidak", "Ya"])
    st.markdown('</div>', unsafe_allow_html=True)

# Tombol Diagnosa
if st.button("🔍 LAKUKAN DIAGNOSA", type="primary", use_container_width=True):
    # LOGIKA IF-ELSE SEDERHANA
    if demam == "Ya":
        if batuk == "Ya":
            if penciuman == "Ya":
                hasil = "POSITIF"
                keterangan = "Tingkat Keparahan: Tinggi"
            else:
                if sesak == "Ya":
                    hasil = "POSITIF"
                    keterangan = "Tingkat Keparahan: Sedang"
                else:
                    if lelah == "Ya":
                        hasil = "POSITIF"
                        keterangan = "Tingkat Keparahan: Ringan"
                    else:
                        hasil = "NEGATIF"
                        keterangan = "Tidak ada gejala berat"
        else:
            hasil = "NEGATIF"
            keterangan = "Gejala tidak spesifik"
    else:
        if kontak == "Ya":
            hasil = "POSITIF"
            keterangan = "Tingkat Keparahan: Ringan (OTG)"
        else:
            hasil = "NEGATIF"
            keterangan = "Tidak ada faktor risiko"

    # Tampilkan Hasil
    st.markdown("### 📋 HASIL DIAGNOSA")
    
    if hasil == "POSITIF":
        st.markdown(f'<div class="result-positive">🔴 COVID-19 POSITIF</div>', unsafe_allow_html=True)
        st.info(f"**Keterangan:** {keterangan}")
        
        # Rekomendasi untuk positif
        with st.expander("📝 Rekomendasi Tindakan", expanded=True):
            st.write("1. Segera lakukan tes PCR konfirmasi")
            st.write("2. Lakukan isolasi mandiri minimal 5 hari")
            st.write("3. Pantau saturasi oksigen secara berkala")
            st.write("4. Hubungi dokter jika gejala memburuk")
            st.write("5. Gunakan masker jika harus berinteraksi")
    else:
        st.markdown(f'<div class="result-negative">🟢 COVID-19 NEGATIF</div>', unsafe_allow_html=True)
        st.success(f"**Keterangan:** {keterangan}")
        
        # Tips untuk negatif
        with st.expander("🛡️ Tips Pencegahan", expanded=True):
            st.write("1. Tetap jaga protokol kesehatan")
            st.write("2. Gunakan masker di tempat umum")
            st.write("3. Rutin cuci tangan dengan sabun")
            st.write("4. Jaga jarak fisik minimal 1 meter")
            st.write("5. Hindari kerumunan")
