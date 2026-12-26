import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Prediksi Pindah Kerja | BengKod DS",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    html, body, [class*="css"], .stApp {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
        background-color: #0f1117;
        color: #e2e8f0;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1f2e 0%, #111827 100%);
        border-right: 1px solid #1e293b;
    }
    [data-testid="stSidebar"] * { color: #e2e8f0 !important; }
    [data-testid="stSidebar"] .stMetric {
        background: #1e293b;
        border-radius: 10px;
        padding: 10px 14px;
        margin-bottom: 8px;
        border: 1px solid #334155;
    }
    [data-testid="stSidebar"] [data-testid="stMetricValue"] {
        font-size: 1.3rem !important;
        font-weight: 700 !important;
        color: #38bdf8 !important;
    }
    [data-testid="stSidebar"] [data-testid="stMetricLabel"] {
        font-size: 0.72rem !important;
        color: #94a3b8 !important;
    }

    /* Hero banner */
    .hero-banner {
        background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 50%, #2563eb 100%);
        border-radius: 16px;
        padding: 2rem 2.4rem;
        margin-bottom: 1.6rem;
        border: 1px solid #3b82f6;
        box-shadow: 0 20px 40px rgba(37, 99, 235, 0.25);
        position: relative;
        overflow: hidden;
    }
    .hero-banner::before {
        content: '';
        position: absolute;
        top: -60px; right: -60px;
        width: 200px; height: 200px;
        border-radius: 50%;
        background: rgba(255,255,255,0.05);
    }
    .hero-banner::after {
        content: '';
        position: absolute;
        bottom: -40px; left: 40%;
        width: 160px; height: 160px;
        border-radius: 50%;
        background: rgba(255,255,255,0.03);
    }
    .hero-title {
        font-size: 1.75rem;
        font-weight: 800;
        color: #ffffff;
        margin: 0 0 0.4rem 0;
        letter-spacing: -0.5px;
    }
    .hero-sub {
        font-size: 0.88rem;
        color: #bfdbfe;
        margin: 0;
        line-height: 1.6;
    }
    .hero-badges {
        display: flex;
        gap: 10px;
        margin-top: 1rem;
        flex-wrap: wrap;
    }
    .badge {
        background: rgba(255,255,255,0.12);
        border: 1px solid rgba(255,255,255,0.2);
        border-radius: 20px;
        padding: 4px 14px;
        font-size: 0.75rem;
        color: #e0f2fe;
        font-weight: 500;
    }

    /* Section cards */
    .section-card {
        background: #1e293b;
        border: 1px solid #334155;
        border-radius: 14px;
        padding: 1.4rem 1.6rem;
        margin-bottom: 1rem;
    }
    .section-title {
        font-size: 0.8rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
        color: #64748b;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .section-title span { font-size: 1rem; }

    /* Input overrides */
    [data-testid="stNumberInput"] input,
    [data-testid="stSelectbox"] > div > div {
        background: #0f1117 !important;
        border: 1px solid #334155 !important;
        border-radius: 8px !important;
        color: #e2e8f0 !important;
    }
    [data-testid="stNumberInput"] input:focus,
    [data-testid="stSelectbox"] > div > div:focus {
        border-color: #3b82f6 !important;
        box-shadow: 0 0 0 3px rgba(59,130,246,0.2) !important;
    }
    label { color: #94a3b8 !important; font-size: 0.82rem !important; font-weight: 500 !important; }

    /* Predict button */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #2563eb, #1d4ed8) !important;
        border: none !important;
        border-radius: 10px !important;
        font-size: 1rem !important;
        font-weight: 700 !important;
        padding: 0.75rem 2rem !important;
        color: white !important;
        box-shadow: 0 4px 15px rgba(37,99,235,0.4) !important;
        transition: all 0.2s !important;
        letter-spacing: 0.3px;
    }
    .stButton > button[kind="primary"]:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 8px 25px rgba(37,99,235,0.5) !important;
    }

    /* Result cards */
    .result-leave {
        background: linear-gradient(135deg, #450a0a, #7f1d1d);
        border: 1px solid #ef4444;
        border-radius: 14px;
        padding: 1.4rem 1.6rem;
        margin-bottom: 1rem;
        box-shadow: 0 8px 25px rgba(239,68,68,0.2);
    }
    .result-stay {
        background: linear-gradient(135deg, #052e16, #14532d);
        border: 1px solid #22c55e;
        border-radius: 14px;
        padding: 1.4rem 1.6rem;
        margin-bottom: 1rem;
        box-shadow: 0 8px 25px rgba(34,197,94,0.2);
    }
    .result-label {
        font-size: 1.15rem;
        font-weight: 700;
        margin-bottom: 0.4rem;
    }
    .result-desc { font-size: 0.86rem; color: #cbd5e1; line-height: 1.6; }

    /* Metric row */
    .metric-row {
        display: flex;
        gap: 12px;
        margin: 1rem 0;
        flex-wrap: wrap;
    }
    .metric-box {
        flex: 1;
        min-width: 100px;
        background: #1e293b;
        border: 1px solid #334155;
        border-radius: 10px;
        padding: 0.9rem 1rem;
        text-align: center;
    }
    .metric-box-val {
        font-size: 1.4rem;
        font-weight: 700;
        color: #38bdf8;
    }
    .metric-box-lbl {
        font-size: 0.72rem;
        color: #64748b;
        margin-top: 2px;
        font-weight: 500;
    }

    /* Progress bar */
    .prob-bar-wrap { margin: 1rem 0; }
    .prob-bar-label {
        display: flex;
        justify-content: space-between;
        font-size: 0.78rem;
        color: #94a3b8;
        margin-bottom: 6px;
        font-weight: 500;
    }
    .prob-bar-bg {
        background: #1e293b;
        border-radius: 999px;
        height: 10px;
        overflow: hidden;
        border: 1px solid #334155;
    }
    .prob-bar-fill-leave {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #ef4444, #f97316);
        transition: width 0.6s ease;
    }
    .prob-bar-fill-stay {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #22c55e, #10b981);
        transition: width 0.6s ease;
    }

    /* Tabs */
    [data-testid="stTabs"] [role="tablist"] {
        background: #1e293b;
        border-radius: 10px;
        padding: 4px;
        border: 1px solid #334155;
        gap: 4px;
    }
    [data-testid="stTabs"] button[role="tab"] {
        border-radius: 8px !important;
        font-weight: 600 !important;
        font-size: 0.85rem !important;
        color: #64748b !important;
        padding: 0.5rem 1.2rem !important;
    }
    [data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
        background: #2563eb !important;
        color: #ffffff !important;
        box-shadow: 0 2px 8px rgba(37,99,235,0.3) !important;
    }

    /* Table */
    [data-testid="stDataFrame"] {
        border-radius: 10px !important;
        overflow: hidden !important;
        border: 1px solid #334155 !important;
    }

    /* Divider */
    hr { border-color: #1e293b !important; }

    /* Expander */
    [data-testid="stExpander"] {
        background: #1e293b !important;
        border: 1px solid #334155 !important;
        border-radius: 10px !important;
    }

    /* Sidebar brand */
    .sidebar-brand {
        background: linear-gradient(135deg, #1e3a8a, #1d4ed8);
        border-radius: 12px;
        padding: 1rem 1.2rem;
        margin-bottom: 1.2rem;
        text-align: center;
        border: 1px solid #3b82f6;
    }
    .sidebar-brand-title {
        font-size: 1.1rem;
        font-weight: 800;
        color: #ffffff;
        letter-spacing: -0.3px;
    }
    .sidebar-brand-sub {
        font-size: 0.72rem;
        color: #93c5fd;
        margin-top: 2px;
    }

    /* Info pill */
    .info-pill {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: #1e293b;
        border: 1px solid #334155;
        border-radius: 20px;
        padding: 4px 12px;
        font-size: 0.75rem;
        color: #94a3b8;
        margin: 2px;
    }

    /* Feature card */
    .feat-card {
        background: #1e293b;
        border: 1px solid #334155;
        border-radius: 10px;
        padding: 0.9rem 1.1rem;
        margin-bottom: 0.6rem;
    }
    .feat-name { font-weight: 600; font-size: 0.85rem; color: #e2e8f0; }
    .feat-desc { font-size: 0.78rem; color: #64748b; margin-top: 2px; }
    .feat-bar-bg {
        background: #0f1117;
        border-radius: 999px;
        height: 6px;
        margin-top: 8px;
        overflow: hidden;
    }
    .feat-bar-fill {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #3b82f6, #60a5fa);
    }

    /* Hide streamlit default footer */
    footer { visibility: hidden; }
    #MainMenu { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_model():
    return joblib.load("model_pindah_kerja.joblib")


bundle         = load_model()
pipeline       = bundle['pipeline']
features       = bundle['features']
num_features   = bundle['num_features']
cat_options    = bundle.get('cat_options', {})
defaults       = bundle['default_values']
top_features   = bundle.get('top_features', {})
model_name     = bundle.get('model_name', 'Random Forest')
metrics        = bundle.get('metrics', {})
comparison_table = bundle.get('comparison_table', [])

# ── SIDEBAR ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <div class="sidebar-brand-title">🎯 BengKod Data Science</div>
        <div class="sidebar-brand-sub">UAS 2026/2027 · Prediksi Pindah Kerja</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("**🤖 Model Aktif**")
    st.markdown(f"`{model_name}`")
    st.markdown("**⚙️ Pipeline**")
    st.markdown("`Imputer → Scaler/OHE → SMOTE → RF`")
    st.divider()

    st.markdown("**📊 Performa Model (Data Uji)**")
    col_a, col_b = st.columns(2)
    col_a.metric("Accuracy",  f"{metrics.get('accuracy',  0)*100:.2f}%")
    col_b.metric("Precision", f"{metrics.get('precision', 0)*100:.2f}%")
    col_c, col_d = st.columns(2)
    col_c.metric("Recall",    f"{metrics.get('recall',    0)*100:.2f}%")
    col_d.metric("F1-Score",  f"{metrics.get('f1_score',  0)*100:.2f}%")

    st.divider()
    st.markdown("""
    <div style="font-size:0.72rem; color:#475569; line-height:1.7;">
    <b style="color:#64748b;">Dataset</b><br>
    25.000 baris · 22 fitur<br>
    Imbalanced 75:25 → SMOTE<br><br>
    <b style="color:#64748b;">Source</b><br>
    <a href="https://github.com/AqilBintang/uas-data-science"
       style="color:#3b82f6;">github.com/AqilBintang</a>
    </div>
    """, unsafe_allow_html=True)

# ── HERO ─────────────────────────────────────────────────────────────
acc_pct = metrics.get('accuracy', 0) * 100
f1_pct  = metrics.get('f1_score', 0) * 100

st.markdown(f"""
<div class="hero-banner">
    <div class="hero-title">🎯 Prediksi Keinginan Pindah Kerja Peserta Pelatihan</div>
    <div class="hero-sub">
        Sistem prediksi berbasis <b>Machine Learning</b> untuk mengidentifikasi peserta pelatihan
        Data Science yang berpotensi mencari pekerjaan baru — membantu perusahaan mengoptimalkan
        strategi rekrutmen dan kualitas program pelatihan.
    </div>
    <div class="hero-badges">
        <span class="badge">🌲 {model_name}</span>
        <span class="badge">✅ Accuracy {acc_pct:.1f}%</span>
        <span class="badge">📈 F1-Score {f1_pct:.2f}%</span>
        <span class="badge">🔢 22 Fitur</span>
        <span class="badge">⚖️ SMOTE Balanced</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ── TABS ─────────────────────────────────────────────────────────────
tab_pred, tab_insight, tab_about = st.tabs([
    "🔮  Simulasi & Prediksi",
    "📊  Evaluasi & Insight",
    "📖  Tentang Proyek"
])

# ════════════════════════════════════════════════════════════════════
# TAB 1: PREDIKSI
# ════════════════════════════════════════════════════════════════════
with tab_pred:
    st.markdown("#### Masukkan Data Peserta")
    st.markdown(
        "<p style='font-size:0.83rem;color:#64748b;margin-top:-8px;'>"
        "Isi seluruh field di bawah sesuai profil peserta, lalu klik tombol prediksi.</p>",
        unsafe_allow_html=True
    )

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

    def render_input(col):
        label = col.replace('_', ' ').title()
        if col in num_features:
            return st.number_input(label=label, value=float(defaults[col]), key=f"inp_{col}")
        opts = cat_options.get(col, [str(defaults[col])])
        dval = str(defaults[col])
        idx  = opts.index(dval) if dval in opts else 0
        return st.selectbox(label=label, options=opts, index=idx, key=f"inp_{col}")

    user_input = {}
    c1, c2, c3 = st.columns(3, gap="medium")

    with c1:
        st.markdown("""
        <div class="section-title"><span>🏙️</span> Demografi &amp; Pendidikan</div>
        """, unsafe_allow_html=True)
        for col in grup_demografi:
            if col in features:
                user_input[col] = render_input(col)

    with c2:
        st.markdown("""
        <div class="section-title"><span>💼</span> Pengalaman &amp; Pekerjaan</div>
        """, unsafe_allow_html=True)
        for col in grup_pekerjaan:
            if col in features:
                user_input[col] = render_input(col)

    with c3:
        st.markdown("""
        <div class="section-title"><span>🎓</span> Pelatihan &amp; Aktivitas</div>
        """, unsafe_allow_html=True)
        for col in grup_pelatihan:
            if col in features:
                user_input[col] = render_input(col)

    for col in features:
        if col not in user_input:
            user_input[col] = defaults[col]

    input_df = pd.DataFrame([user_input])[features]

    st.markdown("<br>", unsafe_allow_html=True)
    predict_btn = st.button("🔮  Prediksi Keinginan Pindah Kerja", type="primary", use_container_width=True)

    if predict_btn:
        pred   = int(pipeline.predict(input_df)[0])
        probas = pipeline.predict_proba(input_df)[0]
        p_stay = float(probas[0])
        p_leave = float(probas[1])

        st.markdown("<br>", unsafe_allow_html=True)
        res_l, res_r = st.columns([1.4, 1], gap="large")

        with res_l:
            if pred == 1:
                st.markdown(f"""
                <div class="result-leave">
                    <div class="result-label" style="color:#fca5a5;">
                        🚨 Berpotensi Ingin Pindah Kerja
                    </div>
                    <div class="result-desc">
                        Peserta diprediksi <b>aktif mencari pekerjaan baru</b>.
                        Probabilitas pindah sebesar <b>{p_leave*100:.1f}%</b>.
                        Disarankan untuk memberikan perhatian khusus, program retensi,
                        atau penawaran jalur karir yang lebih menarik.
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="result-stay">
                    <div class="result-label" style="color:#86efac;">
                        ✅ Cenderung Bertahan di Pekerjaan Saat Ini
                    </div>
                    <div class="result-desc">
                        Peserta diprediksi <b>tidak ingin pindah kerja</b> dalam waktu dekat.
                        Probabilitas bertahan sebesar <b>{p_stay*100:.1f}%</b>.
                        Peserta berpotensi menjadi kandidat rekrutmen yang solid.
                    </div>
                </div>
                """, unsafe_allow_html=True)

            # Metric row
            st.markdown(f"""
            <div class="metric-row">
                <div class="metric-box">
                    <div class="metric-box-val">{'Pindah' if pred==1 else 'Bertahan'}</div>
                    <div class="metric-box-lbl">Keputusan</div>
                </div>
                <div class="metric-box">
                    <div class="metric-box-val" style="color:#22c55e;">{p_stay*100:.1f}%</div>
                    <div class="metric-box-lbl">Prob. Bertahan</div>
                </div>
                <div class="metric-box">
                    <div class="metric-box-val" style="color:#ef4444;">{p_leave*100:.1f}%</div>
                    <div class="metric-box-lbl">Prob. Pindah</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Custom progress bar
            st.markdown(f"""
            <div class="prob-bar-wrap">
                <div class="prob-bar-label">
                    <span>🟢 Bertahan ({p_stay*100:.1f}%)</span>
                    <span>🔴 Pindah ({p_leave*100:.1f}%)</span>
                </div>
                <div class="prob-bar-bg">
                    <div class="prob-bar-fill-{'leave' if pred==1 else 'stay'}"
                         style="width:{p_leave*100:.1f}%"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        with res_r:
            st.markdown("**📊 Distribusi Probabilitas**")
            prob_df = pd.DataFrame({
                'Kelas': ['Bertahan (0)', 'Ingin Pindah (1)'],
                'Probabilitas (%)': [round(p_stay*100, 2), round(p_leave*100, 2)]
            }).set_index('Kelas')
            st.bar_chart(prob_df, height=220, color="#3b82f6")

            # Risk level indicator
            risk = p_leave * 100
            if risk < 25:
                risk_label, risk_color = "🟢 Risiko Rendah", "#22c55e"
            elif risk < 50:
                risk_label, risk_color = "🟡 Risiko Sedang", "#eab308"
            elif risk < 75:
                risk_label, risk_color = "🟠 Risiko Tinggi", "#f97316"
            else:
                risk_label, risk_color = "🔴 Risiko Sangat Tinggi", "#ef4444"

            st.markdown(f"""
            <div style="background:#1e293b; border:1px solid #334155; border-radius:10px;
                        padding:0.9rem 1.1rem; margin-top:0.6rem; text-align:center;">
                <div style="font-size:0.75rem; color:#64748b; font-weight:600;
                            text-transform:uppercase; letter-spacing:0.5px;">Tingkat Risiko</div>
                <div style="font-size:1.1rem; font-weight:700; color:{risk_color};
                            margin-top:4px;">{risk_label}</div>
                <div style="font-size:0.78rem; color:#475569; margin-top:2px;">
                    Skor risiko: {risk:.1f} / 100
                </div>
            </div>
            """, unsafe_allow_html=True)

    with st.expander("📋 Lihat Ringkasan Data Input"):
        st.dataframe(
            input_df.T.rename(columns={0: "Nilai"}),
            use_container_width=True
        )


# ════════════════════════════════════════════════════════════════════
# TAB 2: EVALUASI & INSIGHT
# ════════════════════════════════════════════════════════════════════
with tab_insight:
    # Feature importance
    if top_features:
        st.markdown("#### 🏆 Top 10 Fitur Paling Berpengaruh")
        st.markdown(
            "<p style='font-size:0.83rem;color:#64748b;margin-top:-8px;'>"
            "Fitur-fitur berikut paling menentukan apakah seorang peserta ingin pindah kerja, "
            "berdasarkan <i>feature importance</i> Random Forest.</p>",
            unsafe_allow_html=True
        )

        fi_items  = list(top_features.items())
        max_score = fi_items[0][1] if fi_items else 1

        feat_desc_map = {
            'skor_kepuasan_kerja':             'Skor kepuasan kerja peserta (skala rendah–tinggi)',
            'akses_lamaran_linkedin_sering':   'Frekuensi sering mengakses lamaran di LinkedIn',
            'akses_lamaran_linkedin_tidak pernah': 'Tidak pernah mengakses lamaran di LinkedIn',
            'indeks_pembangunan_kota':         'Indeks pembangunan ekonomi kota asal (0–1)',
            'persentase_kenaikan_gaji':        'Persentase kenaikan gaji terakhir yang diterima',
            'ukuran_perusahaan_50-99':         'Perusahaan berukuran kecil (50–99 karyawan)',
            'estimasi_gaji_bulanan_juta':      'Estimasi gaji bulanan dalam juta Rupiah',
            'kode_kota_k21':                   'Peserta berasal dari kota dengan kode k21',
            'skor_tes_awal':                   'Skor tes awal masuk program pelatihan (0–100)',
            'lama_pengalaman_thn':             'Total lama pengalaman kerja dalam tahun',
        }

        for i, (feat, score) in enumerate(fi_items):
            pct = (score / max_score) * 100
            desc = feat_desc_map.get(feat, feat.replace('_', ' ').title())
            st.markdown(f"""
            <div class="feat-card">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <div>
                        <div class="feat-name">#{i+1}  {feat}</div>
                        <div class="feat-desc">{desc}</div>
                    </div>
                    <div style="font-size:0.9rem; font-weight:700; color:#38bdf8;
                                white-space:nowrap; margin-left:1rem;">
                        {score:.4f}
                    </div>
                </div>
                <div class="feat-bar-bg">
                    <div class="feat-bar-fill" style="width:{pct:.1f}%"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # 9 model comparison
    if comparison_table:
        st.markdown("#### 📋 Ringkasan Evaluasi 9 Model")
        st.markdown(
            "<p style='font-size:0.83rem;color:#64748b;margin-top:-8px;'>"
            "Perbandingan 3 kategori model × 3 skenario eksperimen.</p>",
            unsafe_allow_html=True
        )

        df_cmp = pd.DataFrame(comparison_table)
        # Format angka
        for col in ['Accuracy', 'Precision', 'Recall', 'F1-Score']:
            if col in df_cmp.columns:
                df_cmp[col] = df_cmp[col].apply(lambda x: f"{x*100:.2f}%")

        st.dataframe(df_cmp, use_container_width=True, hide_index=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Key insights
    st.markdown("#### 💡 Key Insights")
    insights = [
        ("🏆", "#3b82f6", "Model Terbaik",
         "Random Forest dengan Hyperparameter Tuning mencapai Accuracy 90.28% dan F1-Score 79.73% "
         "pada data uji yang bersih (bebas data leakage)."),
        ("📈", "#22c55e", "Dampak Preprocessing",
         "Penerapan preprocessing (SMOTE, StandardScaler, OHE, penghapusan kolom leakage) "
         "meningkatkan Recall dari ~50% menjadi ~76% dibandingkan skenario Direct Modeling."),
        ("😟", "#ef4444", "Faktor Risiko Utama",
         "Kepuasan kerja rendah, sering buka LinkedIn, kenaikan gaji kecil, dan indeks "
         "pembangunan kota tinggi adalah indikator terkuat keinginan pindah kerja."),
        ("⚖️", "#eab308", "Ketidakseimbangan Kelas",
         "Dataset imbalanced 75:25 (Bertahan vs Pindah). SMOTE diterapkan hanya pada data latih "
         "untuk mencegah bias model terhadap kelas mayoritas."),
    ]
    col_i1, col_i2 = st.columns(2, gap="medium")
    for i, (icon, color, title, desc) in enumerate(insights):
        col = col_i1 if i % 2 == 0 else col_i2
        col.markdown(f"""
        <div style="background:#1e293b; border:1px solid #334155; border-left:4px solid {color};
                    border-radius:10px; padding:1rem 1.2rem; margin-bottom:0.8rem;">
            <div style="font-size:1rem; font-weight:700; color:#e2e8f0; margin-bottom:4px;">
                {icon} {title}
            </div>
            <div style="font-size:0.82rem; color:#94a3b8; line-height:1.6;">{desc}</div>
        </div>
        """, unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════
# TAB 3: TENTANG PROYEK
# ════════════════════════════════════════════════════════════════════
with tab_about:
    col_about1, col_about2 = st.columns([1.2, 1], gap="large")

    with col_about1:
        st.markdown("#### 📖 Tentang Proyek")
        st.markdown("""
        <div style="font-size:0.88rem; color:#94a3b8; line-height:1.8;">
        Proyek ini merupakan <b style="color:#e2e8f0;">Ujian Akhir Semester (UAS)</b>
        mata kuliah <b style="color:#e2e8f0;">Bengkel Koding Data Science 2026/2027</b>.
        <br><br>
        Tujuan utamanya adalah membangun sistem prediksi untuk mengidentifikasi
        peserta pelatihan yang berpotensi ingin pindah kerja, sehingga perusahaan dapat:
        </div>
        """, unsafe_allow_html=True)

        goals = [
            "Mengoptimalkan strategi rekrutmen dari peserta pelatihan",
            "Merencanakan program retensi yang lebih tepat sasaran",
            "Meningkatkan kualitas dan efisiensi program pelatihan",
            "Mengelompokkan peserta berdasarkan potensi bergabung",
        ]
        for g in goals:
            st.markdown(f"""
            <div style="display:flex; align-items:flex-start; gap:8px; margin:6px 0;
                        font-size:0.84rem; color:#94a3b8;">
                <span style="color:#3b82f6; margin-top:2px;">▸</span>
                <span>{g}</span>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("#### 🔬 Metodologi")
        steps = [
            ("1", "#6366f1", "Exploratory Data Analysis",
             "Eksplorasi 25.000 data, audit kualitas, identifikasi missing value & leakage"),
            ("2", "#3b82f6", "Direct Modeling",
             "3 model baseline tanpa preprocessing (LR, RF, Voting Classifier)"),
            ("3", "#06b6d4", "Preprocessing + Modeling",
             "Cleaning, encoding, scaling, SMOTE → rebuild 3 model"),
            ("4", "#10b981", "Hyperparameter Tuning",
             "RandomizedSearchCV + StratifiedKFold(3) dengan scoring F1"),
            ("5", "#f59e0b", "Perbandingan 9 Model",
             "Tabel evaluasi, feature importance, pemilihan model terbaik"),
            ("6", "#ef4444", "Deployment",
             "Simpan ImbPipeline ke .joblib → Streamlit app → GitHub → Streamlit Cloud"),
        ]
        for num, color, title, desc in steps:
            st.markdown(f"""
            <div style="display:flex; gap:12px; align-items:flex-start;
                        margin-bottom:10px; padding:10px 14px;
                        background:#1e293b; border-radius:10px; border:1px solid #334155;">
                <div style="background:{color}; color:white; border-radius:50%;
                            width:26px; height:26px; display:flex; align-items:center;
                            justify-content:center; font-size:0.75rem; font-weight:700;
                            flex-shrink:0;">{num}</div>
                <div>
                    <div style="font-size:0.85rem; font-weight:600; color:#e2e8f0;">{title}</div>
                    <div style="font-size:0.78rem; color:#64748b; margin-top:2px;">{desc}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with col_about2:
        st.markdown("#### 📦 Spesifikasi Teknis")

        specs = [
            ("🤖 Algoritma",        "Random Forest Classifier"),
            ("🔧 Skenario",         "Hyperparameter Tuning"),
            ("📊 Dataset",          "25.000 baris · 22 fitur"),
            ("⚖️ Imbalance Handling","SMOTE (hanya data latih)"),
            ("🔀 Split Ratio",      "80% train / 20% test"),
            ("🔁 Cross-Validation", "StratifiedKFold (n=3)"),
            ("📏 Scoring Metric",   "F1-Score (kelas 1)"),
            ("🎯 Accuracy",         f"{metrics.get('accuracy',0)*100:.2f}%"),
            ("🎯 Precision",        f"{metrics.get('precision',0)*100:.2f}%"),
            ("🎯 Recall",           f"{metrics.get('recall',0)*100:.2f}%"),
            ("🎯 F1-Score",         f"{metrics.get('f1_score',0)*100:.2f}%"),
        ]
        for label, value in specs:
            st.markdown(f"""
            <div style="display:flex; justify-content:space-between; align-items:center;
                        padding:8px 14px; background:#1e293b; border-radius:8px;
                        border:1px solid #334155; margin-bottom:6px;">
                <span style="font-size:0.82rem; color:#64748b;">{label}</span>
                <span style="font-size:0.82rem; font-weight:600; color:#e2e8f0;">{value}</span>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("#### 🔗 Links")
        st.markdown("""
        <div style="display:flex; flex-direction:column; gap:8px;">
            <a href="https://github.com/AqilBintang/uas-data-science"
               target="_blank"
               style="display:flex; align-items:center; gap:10px; background:#1e293b;
                      border:1px solid #334155; border-radius:10px; padding:12px 16px;
                      text-decoration:none; color:#e2e8f0; font-size:0.85rem; font-weight:600;">
                <span style="font-size:1.2rem;">🐙</span>
                <div>
                    <div>GitHub Repository</div>
                    <div style="font-size:0.75rem; color:#64748b;">AqilBintang/uas-data-science</div>
                </div>
            </a>
            <a href="https://www.kaggle.com/datasets/muhaldo/prediksi-pindah-kerja"
               target="_blank"
               style="display:flex; align-items:center; gap:10px; background:#1e293b;
                      border:1px solid #334155; border-radius:10px; padding:12px 16px;
                      text-decoration:none; color:#e2e8f0; font-size:0.85rem; font-weight:600;">
                <span style="font-size:1.2rem;">📂</span>
                <div>
                    <div>Dataset Kaggle</div>
                    <div style="font-size:0.75rem; color:#64748b;">Prediksi Pindah Kerja · 25.000 records</div>
                </div>
            </a>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("#### 🧪 Keterangan Fitur")
        feat_groups = {
            "🏙️ Demografi & Pendidikan": [
                ("kode_kota", "Kode kota asal peserta"),
                ("indeks_pembangunan_kota", "Indeks pembangunan kota (0–1)"),
                ("jenis_kelamin", "Jenis kelamin peserta"),
                ("status_kuliah", "Status perkuliahan saat ini"),
                ("pendidikan", "Jenjang pendidikan terakhir"),
                ("jurusan", "Bidang jurusan pendidikan"),
                ("kegiatan_ekstrakurikuler", "Aktif di kegiatan ekstrakurikuler"),
            ],
            "💼 Pengalaman & Pekerjaan": [
                ("pengalaman_relevan", "Memiliki pengalaman kerja relevan"),
                ("lama_pengalaman_thn", "Total pengalaman kerja (tahun)"),
                ("jeda_pindah_kerja_thn", "Jeda antara pekerjaan (tahun)"),
                ("ukuran_perusahaan", "Jumlah karyawan perusahaan saat ini"),
                ("tipe_perusahaan", "Jenis perusahaan tempat bekerja"),
                ("skor_kepuasan_kerja", "Skor kepuasan kerja (rendah → berisiko)"),
                ("persentase_kenaikan_gaji", "Persentase kenaikan gaji terakhir"),
                ("estimasi_gaji_bulanan_juta", "Estimasi gaji bulanan (juta Rp)"),
                ("jarak_rumah_ke_kantor_km", "Jarak rumah ke kantor (km)"),
            ],
            "🎓 Pelatihan & Aktivitas": [
                ("jam_pelatihan", "Total jam pelatihan yang diselesaikan"),
                ("skor_tes_awal", "Skor tes awal peserta (0–100)"),
                ("jumlah_modul_selesai", "Jumlah modul pelatihan selesai"),
                ("sumber_info", "Sumber info program pelatihan"),
                ("akses_lamaran_linkedin", "Frekuensi buka lamaran LinkedIn"),
                ("sertifikasi_it", "Sertifikasi IT yang dimiliki"),
            ],
        }
        for group_title, items in feat_groups.items():
            with st.expander(group_title, expanded=False):
                for feat, desc in items:
                    st.markdown(f"""
                    <div style="display:flex; gap:8px; padding:5px 0;
                                border-bottom:1px solid #1e293b; font-size:0.8rem;">
                        <code style="color:#38bdf8; background:#0f1117;
                                     padding:1px 6px; border-radius:4px;
                                     white-space:nowrap;">{feat}</code>
                        <span style="color:#94a3b8;">{desc}</span>
                    </div>
                    """, unsafe_allow_html=True)
