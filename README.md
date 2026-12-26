# Prediksi Keinginan Pindah Kerja Peserta Pelatihan

**UAS Bengkel Koding Data Science 2026/2027**

Aplikasi web berbasis Streamlit untuk memprediksi apakah peserta pelatihan Data Science berpotensi ingin pindah kerja, dibangun menggunakan model *machine learning* Random Forest dengan pipeline preprocessing lengkap.

---

## Deskripsi Proyek

Perusahaan penyelenggara pelatihan Data Science membutuhkan sistem prediksi untuk mengidentifikasi peserta yang berpotensi mencari pekerjaan baru. Dengan mengetahui peserta mana yang kemungkinan besar ingin pindah kerja, perusahaan dapat menyesuaikan strategi rekrutmen, meningkatkan kualitas pelatihan, dan mengoptimalkan pengelompokan peserta.

**Target prediksi:** `ingin_pindah_kerja`
- `0` = Peserta cenderung bertahan / tidak ingin pindah kerja
- `1` = Peserta berpotensi ingin pindah kerja

---

## Model Terbaik

| Atribut | Detail |
|---------|--------|
| **Algoritma** | Random Forest Classifier |
| **Skenario** | Hyperparameter Tuning |
| **Pipeline** | `ImbPipeline`: SimpleImputer → StandardScaler / OneHotEncoder → SMOTE → RandomForestClassifier |
| **Accuracy** | 90.28% |
| **Precision** | 83.49% |
| **Recall** | 76.30% |
| **F1-Score** | 79.73% |

Model dipilih sebagai yang terbaik dari 9 kombinasi eksperimen (3 kategori model × 3 skenario) berdasarkan F1-Score tertinggi di antara model yang bebas *data leakage*.

---

## Fitur yang Digunakan (22 Fitur)

| Grup | Fitur |
|------|-------|
| **Demografi & Pendidikan** | `kode_kota`, `indeks_pembangunan_kota`, `jenis_kelamin`, `status_kuliah`, `pendidikan`, `jurusan`, `kegiatan_ekstrakurikuler` |
| **Pengalaman & Pekerjaan** | `pengalaman_relevan`, `lama_pengalaman_thn`, `jeda_pindah_kerja_thn`, `ukuran_perusahaan`, `tipe_perusahaan`, `skor_kepuasan_kerja`, `persentase_kenaikan_gaji`, `estimasi_gaji_bulanan_juta`, `jarak_rumah_ke_kantor_km` |
| **Pelatihan & Aktivitas** | `jam_pelatihan`, `skor_tes_awal`, `jumlah_modul_selesai`, `sumber_info`, `akses_lamaran_linkedin`, `sertifikasi_it` |

**Fitur terpenting** (berdasarkan *feature importance* Random Forest):
1. `skor_kepuasan_kerja` — skor kepuasan kerja peserta
2. `akses_lamaran_linkedin` — frekuensi mengakses lamaran di LinkedIn
3. `indeks_pembangunan_kota` — indeks pembangunan kota asal peserta
4. `persentase_kenaikan_gaji` — persentase kenaikan gaji terakhir
5. `estimasi_gaji_bulanan_juta` — estimasi gaji bulanan

---

## Struktur Repositori

```
├── app.py                      # Aplikasi Streamlit
├── model_pindah_kerja.joblib   # Model bundle (pipeline + metadata)
├── requirements.txt            # Dependensi Python
└── README.md                   # Dokumentasi ini
```

---

## Cara Menjalankan Secara Lokal

**1. Clone repositori**
```bash
git clone https://github.com/<username>/prediksi-pindah-kerja.git
cd prediksi-pindah-kerja
```

**2. Install dependensi**
```bash
pip install -r requirements.txt
```

**3. Jalankan aplikasi**
```bash
streamlit run app.py
```

Aplikasi akan terbuka di browser pada `http://localhost:8501`.

---

## Deployment

Aplikasi di-deploy ke **Streamlit Cloud** dan dapat diakses secara publik di:

> 🔗 `https://<username>-prediksi-pindah-kerja-app-<hash>.streamlit.app`

---

## Dependensi

```
streamlit
pandas
numpy
scikit-learn==1.9.1
imbalanced-learn==0.14.2
joblib==1.6.0
```

> **Catatan:** Versi `scikit-learn` dan `imbalanced-learn` di-*pin* secara eksplisit agar kompatibel dengan model yang tersimpan di file `.joblib`.

---

## Dataset

- **Sumber:** [Dataset UAS Bengkel Koding — Prediksi Keinginan Pindah Kerja](https://www.kaggle.com/datasets/muhaldo/prediksi-pindah-kerja)
- **Jumlah sampel:** 25.000 baris × 27 kolom
- **Target:** `ingin_pindah_kerja` (imbalanced: 74.9% kelas 0, 25.1% kelas 1)

---

## Metodologi

Proyek ini mengikuti pipeline data science end-to-end:

1. **EDA** — eksplorasi data, identifikasi missing value, audit kualitas data, visualisasi distribusi target, analisis korelasi
2. **Direct Modeling** — pelatihan 3 model (Logistic Regression, Random Forest, Voting Classifier) tanpa preprocessing lanjutan
3. **Modeling dengan Preprocessing** — penanganan missing value, encoding, scaling, penghapusan kolom leakage, penyeimbangan kelas dengan SMOTE
4. **Hyperparameter Tuning** — optimasi dengan `RandomizedSearchCV` dan `StratifiedKFold(n_splits=3)`, metrik: F1-Score
5. **Perbandingan & Analisis** — tabel perbandingan 9 model, feature importance, pemilihan model terbaik
6. **Deployment** — simpan model ke `.joblib`, bangun aplikasi Streamlit, deploy ke Streamlit Cloud

---

*UAS Bengkel Koding Data Science — 2026/2027*
"# uas-data-science" 
