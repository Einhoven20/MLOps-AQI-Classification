# MLOps – Real-Time Air Quality Risk Classification

Repositori ini berisi fondasi pipeline Machine Learning Operations (MLOps) untuk sistem klasifikasi risiko kualitas udara secara real-time menggunakan data dari OpenWeather API.

Proyek ini dirancang untuk mengimplementasikan praktik AI production system pada data lingkungan yang bersifat dinamis. Pipeline yang dibangun mencakup proses data ingestion, feature engineering, model training, deteksi data drift, serta monitoring model.

Sistem bertujuan untuk mengklasifikasikan tingkat risiko kualitas udara berdasarkan indikator polutan dan variabel meteorologis sehingga dapat digunakan sebagai komponen pendukung sistem monitoring lingkungan berbasis AI.

---

# Tujuan Proyek

Tujuan utama proyek ini adalah membangun pipeline MLOps yang mampu:

- Mengambil data kualitas udara dan cuaca secara real-time dari OpenWeather API
- Melakukan transformasi data time-series
- Mengembangkan model klasifikasi risiko kualitas udara
- Mendeteksi perubahan distribusi data (data drift)
- Mengimplementasikan continuous training
- Menyediakan API endpoint untuk prediksi model

Pendekatan ini memungkinkan sistem AI tetap adaptif terhadap perubahan kondisi lingkungan.

---

# Struktur Direktori Proyek

Struktur repositori mengikuti konvensi Cookiecutter Data Science, yang umum digunakan dalam proyek machine learning dan MLOps untuk menjaga organisasi kode tetap modular dan reproducible.

```
.
├── .devcontainer/          # Konfigurasi GitHub Codespaces
├── config/                 # File konfigurasi proyek
├── data/
│   ├── raw/                # Data mentah dari API
│   ├── interim/            # Data hasil transformasi sementara
│   ├── processed/          # Dataset siap training
│   └── external/           # Dataset dari sumber eksternal
│
├── docs/                   # Dokumentasi tambahan
├── models/                 # Artefak model terlatih
├── notebooks/              # Notebook eksperimen
├── references/             # Data dictionary dan referensi
├── reports/
│   └── figures/            # Visualisasi untuk laporan
│
├── src/                    # Source code utama
│   └── aqi_project/
│       ├── __init__.py
│       └── hello.py
│
├── requirements.txt        # Dependensi Python
├── Makefile                # Utility commands proyek
├── README.md               # Dokumentasi proyek
├── LICENSE                 # Lisensi proyek
└── .gitignore
```

Struktur ini membantu menjaga separasi yang jelas antara data, kode, eksperimen, dan artefak model.

---

# Menjalankan Proyek dengan GitHub Codespaces

Repositori ini telah dikonfigurasi untuk dapat dijalankan menggunakan GitHub Codespaces, sehingga lingkungan pengembangan menjadi konsisten dan reproducible.

## 1. Membuka Codespaces

1. Buka halaman repositori di GitHub
2. Klik tombol Code
3. Pilih tab Codespaces
4. Klik Create Codespace on main

GitHub akan secara otomatis membangun environment pengembangan.

---

## 2. Memverifikasi Python

Setelah Codespace aktif, jalankan perintah berikut di terminal:

```bash
python --version
```

---

## 3. Menginstal Dependensi

Install seluruh dependensi proyek:

```bash
pip install -r requirements.txt
```

---

## 4. Menguji Environment

Jalankan script sederhana berikut untuk memastikan environment telah terkonfigurasi dengan benar:

```bash
python test.py
```

Jika berhasil, akan muncul output:

```
MLOps AQI Project Environment Ready
```

---

# Data Ingestion & Preprocessing Pipeline

Pada tahap ini, sistem mengimplementasikan pipeline awal untuk pengambilan data dinamis (data ingestion) serta prapemrosesan data (preprocessing) menggunakan OpenWeather API.

## 1. Data Ingestion

Skrip `ingest_data.py` digunakan untuk mengambil data kualitas udara dan cuaca secara real-time dari OpenWeather API.

Proses yang dilakukan:

- Mengambil data dari:
  - Air Pollution API
  - Current Weather API
- Menyimpan data mentah dalam format JSON
- Menambahkan timestamp pada nama file untuk mencegah overwrite data

Jalankan perintah berikut:

```bash
python src/aqi_project/ingest_data.py
```

Output sampel akan disimpan di:

```
data/raw/
```

Contoh file yang dihasilkan:

```
air_pollution_20260312_210501.json
weather_20260312_210501.json
```

---

## 2. Data Preprocessing

Skrip `preprocess.py` digunakan untuk memproses data mentah menjadi dataset terstruktur.

Proses yang dilakukan:

- Membaca file JSON terbaru dari folder `data/raw/`
- Melakukan parsing dan flattening struktur JSON
- Menggabungkan data kualitas udara dan cuaca
- Membersihkan dan memilih fitur yang relevan
- Mengubah data menjadi format tabular (CSV)

Jalankan perintah berikut:

```bash
python src/aqi_project/preprocess.py
```

Output akan sampel disimpan di:

```
data/interim/
```

Contoh file yang dihasilkan:

```
cleaned_air_pollution_20260312_210501.csv
```

---

## Data Versioning dengan DVC

Proyek ini menggunakan DVC (Data Version Control) untuk melacak perubahan dataset tanpa menyimpan file besar langsung di Git.

### Inisialisasi

```bash
dvc init
```

### Tracking Dataset

```bash
dvc add data/raw/<file>
dvc add data/interim/<file>
```

### Push ke Storage

```bash
dvc push
```

### Update Dataset

Setelah data baru ditambahkan:

```bash
dvc add data/raw/<file>
dvc add data/interim/<file>
```

### Melihat Perubahan

```bash
dvc diff
```

DVC digunakan untuk memastikan perubahan data antar versi dapat dilacak dengan baik tanpa membebani repositori Git.

## 3. Alur Pipeline

Secara keseluruhan, alur data pada tahap ini adalah sebagai berikut:

```
OpenWeather API
        ↓
Data Ingestion (ingest_data.py)
        ↓
data/raw (JSON)
        ↓
Preprocessing (preprocess.py)
        ↓
data/interim (CSV)
        ↓
Data Versioning Control (DVC)
```

Pipeline ini dirancang untuk mendukung pengambilan data secara berkala serta menjadi fondasi untuk tahap feature engineering dan model training pada tahap selanjutnya.

---

# Branching Strategy

Proyek ini menggunakan GitHub Flow sebagai strategi pengelolaan kode.

```
main
 ├── feat/initial-eda
 ├── feat/data-ingestion
        ↓
     Pull Request
        ↓
       Merge
```

Setiap fitur baru dikembangkan dalam branch terpisah sebelum digabungkan kembali ke branch utama (`main`).

Pendekatan ini memastikan pengembangan kode tetap terstruktur, terkontrol, dan mudah dilacak, serta memisahkan setiap tahapan pengembangan seperti eksplorasi data dan pipeline ingestion.

---

## Model Registry

Model yang digunakan untuk inferensi adalah:

- Model Name: `aqi-classifier`
- Version: 2
- Stage: Production

Model ini dipilih berdasarkan hasil eksperimen MLflow dan menggunakan dataset
global (v2) yang lebih variatif.

Model dapat diakses menggunakan MLflow Model Registry dengan URI: models:/aqi-classifier

---

# Status Proyek

Tahap pengembangan saat ini telah mencakup:

- Inisialisasi struktur proyek MLOps
- Konfigurasi GitHub Codespaces
- Standarisasi dependensi proyek
- Implementasi data ingestion dari OpenWeather API
- Implementasi preprocessing data (cleaning dan transformasi awal)
- Dokumentasi pipeline data ingestion dan preprocessing
- Versioning dan manajemen dataset menggunakan DVC dan remote storage local

Tahapan selanjutnya akan mencakup:

- Feature engineering untuk data time-series
- Pelatihan model klasifikasi risiko kualitas udara
- Implementasi deteksi data drift
- Deployment model sebagai API
- Monitoring performa model

---

# Lisensi

Proyek ini menggunakan lisensi MIT License.

---

# Penulis

Made Deva Wikananda Putra  
Program Studi Teknik Informatika