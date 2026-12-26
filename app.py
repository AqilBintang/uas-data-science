import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Prediksi Keinginan Pindah Kerja",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');
    html, body, [class*="css"], .stApp {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
        background-color: #f4f7fc;
        color: #111827;
    }
    .crm-hero {
        background: linear-gradient(135deg, #1b5ef7 0%, #1448d6 100%);
        border-radius: 18px;
        padding: 1.4rem 1.8rem;
        color: #ffffff;
        margin-bottom: 1.2rem;
        box-shadow: 0 10px 25px rgba(22, 84, 236, 0.18);
    }
    .hero-title { font-size: 1.6rem; font-weight: 700; margin: 0; }
    .hero-sub { font-size: 0.92rem; color: #dbeafe; margin: 0.35rem 0 0 0; }
    .res-stay {
        background-color: #ecfdf3; border: 1px solid #abefc6;
        border-radius: 12px; padding: 1rem 1.2rem; color: #067647; margin-bottom: 1rem;
    }
    .res-leave {
        background-color: #fef3f2; border: 1px solid #fecdca;
        border-radius: 12px; padding: 1rem 1.2rem; color: #b42318; margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_model():
    return joblib.load("model_pindah_kerja.joblib")

bundle = load_model()
pipeline = bundle['pipeline']
features = bundle['features']
num_features = bundle['num_features']
cat_options = bundle.get('cat_options', {})
defaults = bundle['default_values']
top_features = bundle.get('top_features', {})
model_name = bundle.get('model_name', 'Random Forest')
metrics = bundle.get('metrics', {})
comparison_table = bundle.get('comparison_table', [])

with st.sidebar:
    st.title("BengKod DS - UAS")
    st.markdown(f"**Model Aktif:** `{model_name}`")
    st.markdown("**Pipeline:** `Imputer -> Scaler/OHE -> SMOTE -> Classifier`")
    st.divider()
    st.metric("Accuracy (Uji)", f"{metrics.get('accuracy', 0)*100:.2f}%")
    st.metric("Precision (Kelas 1)", f"{metrics.get('precision', 0)*100:.2f}%")
    st.metric("Recall (Kelas 1)", f"{metrics.get('recall', 0)*100:.2f}%")
    st.metric("F1-Score (Kelas 1)", f"{metrics.get('f1_score', 0)*100:.2f}%")

st.markdown(f"""
<div class="crm-hero">
    <h1 class="hero-title">Prediksi Keinginan Pindah Kerja Peserta Pelatihan</h1>
    <p class="hero-sub">Model terbaik: <b>{model_name}</b> | F1-Score Uji: <b>{metrics.get('f1_score', 0):.4f}</b> | Accuracy: <b>{metrics.get('accuracy', 0):.4f}</b></p>
</div>
""", unsafe_allow_html=True)

grup_demografi = [
    'kode_kota', 'indeks_pembangunan_kota', 'jenis_kelamin',
    'status_kuliah', 'pendidikan', 'jurusan', 'kegiatan_ekstrakurikuler'
]
grup_pekerjaan = [
    'pengalaman_relevan', 'lama_pengalaman_thn', 'jeda_pindah_kerja_thn',
    'ukuran_perusahaan', 'tipe_perusahaan', 'skor_kepuasan_kerja',
    'persentase_kenaikan_gaji', 'estimasi_gaji_bulanan_juta', 'jarak_rumah_ke_kantor_km'
]
grup_pelatihan = [
    'jam_pelatihan', 'skor_tes_awal', 'jumlah_modul_selesai',
    'sumber_info', 'akses_lamaran_linkedin', 'sertifikasi_it'
]

def render_input(col, container):
    label = col.replace('_', ' ').title()
    if col in num_features:
        return container.number_input(label=label, value=float(defaults[col]), key=f"inp_{col}")
    options = cat_options.get(col, [str(defaults[col])])
    default_val = str(defaults[col])
    idx = options.index(default_val) if default_val in options else 0
    return container.selectbox(label=label, options=options, index=idx, key=f"inp_{col}")

tab_pred, tab_insight = st.tabs(["Simulasi & Prediksi", "Evaluasi & Feature Importance"])

with tab_pred:
    user_input = {}
    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        with st.container(border=True):
            st.subheader("Demografi & Pendidikan")
            for col in grup_demografi:
                if col in features:
                    user_input[col] = render_input(col, st)
    with c2:
        with st.container(border=True):
            st.subheader("Pengalaman & Pekerjaan")
            for col in grup_pekerjaan:
                if col in features:
                    user_input[col] = render_input(col, st)
    with c3:
        with st.container(border=True):
            st.subheader("Pelatihan & Aktivitas")
            for col in grup_pelatihan:
                if col in features:
                    user_input[col] = render_input(col, st)

    for col in features:
        if col not in user_input:
            user_input[col] = defaults[col]

    input_df = pd.DataFrame([user_input])[features]

    if st.button("Prediksi Keinginan Pindah Kerja", type="primary", use_container_width=True):
        pred = int(pipeline.predict(input_df)[0])
        probas = pipeline.predict_proba(input_df)[0]
        proba_stay, proba_leave = float(probas[0]), float(probas[1])

        res_l, res_r = st.columns([1.3, 1], gap="large")
        with res_l:
            if pred == 1:
                st.markdown(f"""
                <div class="res-leave">
                    <strong>Berpotensi Ingin Pindah Kerja (1)</strong><br>
                    Peserta diprediksi berpotensi mencari pekerjaan baru (probabilitas pindah: <b>{proba_leave*100:.1f}%</b>).
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="res-stay">
                    <strong>Cenderung Bertahan / Tidak Pindah (0)</strong><br>
                    Peserta diprediksi cenderung bertahan di pekerjaan saat ini (probabilitas pindah: <b>{proba_leave*100:.1f}%</b>).
                </div>
                """, unsafe_allow_html=True)

            m1, m2, m3 = st.columns(3)
            m1.metric("Keputusan", "Pindah (1)" if pred == 1 else "Bertahan (0)")
            m2.metric("Prob. Bertahan", f"{proba_stay*100:.1f}%")
            m3.metric("Prob. Pindah", f"{proba_leave*100:.1f}%")
            st.progress(min(max(proba_leave, 0.0), 1.0))

        with res_r:
            prob_df = pd.DataFrame({
                'Kelas': ['Bertahan (0)', 'Ingin Pindah (1)'],
                'Probabilitas': [proba_stay, proba_leave]
            }).set_index('Kelas')
            st.bar_chart(prob_df, height=250)

    with st.expander("Lihat Ringkasan Input"):
        st.dataframe(input_df, use_container_width=True)

with tab_insight:
    if top_features:
        st.subheader(f"Top 10 Fitur Paling Berpengaruh ({model_name})")
        fi_df = pd.DataFrame({
            'Fitur': list(top_features.keys()),
            'Importance': list(top_features.values())
        }).set_index('Fitur')
        st.bar_chart(fi_df, height=340)

    if comparison_table:
        st.subheader("Ringkasan Evaluasi 9 Model")
        st.dataframe(pd.DataFrame(comparison_table), use_container_width=True)

    with st.container(border=True):
        st.subheader("Keterangan Fitur Input")
        st.markdown("""
        - **Demografi & Pendidikan:** `kode_kota` (kode wilayah peserta), `indeks_pembangunan_kota` (0–1), `jenis_kelamin`, `status_kuliah`, `pendidikan`, `jurusan`, `kegiatan_ekstrakurikuler`.
        - **Pengalaman & Pekerjaan:** `pengalaman_relevan`, `lama_pengalaman_thn`, `jeda_pindah_kerja_thn`, `ukuran_perusahaan`, `tipe_perusahaan`, `skor_kepuasan_kerja`, `persentase_kenaikan_gaji`, `estimasi_gaji_bulanan_juta`, `jarak_rumah_ke_kantor_km`.
        - **Pelatihan & Aktivitas:** `jam_pelatihan`, `skor_tes_awal` (0–100), `jumlah_modul_selesai`, `sumber_info`, `akses_lamaran_linkedin`, `sertifikasi_it`.
        """)
