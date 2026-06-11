# MLOps – Real-Time Air Quality Risk Classification

Repositori ini berisi fondasi pipeline Machine Learning Operations (MLOps) untuk sistem klasifikasi risiko kualitas udara secara real-time menggunakan data dari OpenWeather API.

Proyek ini dirancang untuk mengimplementasikan praktik AI production system pada data lingkungan yang bersifat dinamis. Pipeline yang dibangun mencakup proses data ingestion, feature engineering, model training, deteksi data drift, serta monitoring model.

Sistem bertujuan untuk mengklasifikasikan tingkat risiko kualitas udara berdasarkan indikator polutan dan variabel meteorologis sehingga dapat digunakan sebagai komponen pendukung sistem monitoring lingkungan berbasis AI.

## Komponen Utama Proyek

- Python digunakan sebagai bahasa utama untuk pipeline data, training, inference, dan automation.
- MLflow digunakan untuk experiment tracking, penyimpanan artefak model, dan simulasi model registry.
- DVC digunakan untuk versioning dataset dan artefak data agar perubahan data tetap reproducible.
- FastAPI digunakan untuk menyediakan endpoint inference yang ringan dan mudah diintegrasikan.
- Docker Compose digunakan untuk orchestration layanan lokal antara API dan MLflow server.
- GitHub Actions digunakan untuk menjalankan automation pipeline seperti test, training, dan evaluasi.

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

## Pipeline End-to-End

Alur kerja proyek ini mengikuti urutan berikut:

```
OpenWeather API
        ↓
Data ingestion
        ↓
Preprocessing dan cleaning
        ↓
Dataset interim / processed
        ↓
Training model
        ↓
MLflow tracking dan artifact logging
        ↓
Inference API
        ↓
Docker Compose orchestration
        ↓
GitHub Actions automation
```

Pipeline ini dibuat agar setiap tahap dapat dilacak, diuji, dan dijalankan ulang secara konsisten.

---

# Struktur Direktori Proyek

Struktur repositori mengikuti konvensi Cookiecutter Data Science, yang umum digunakan dalam proyek machine learning dan MLOps untuk menjaga organisasi kode tetap modular dan reproducible.

```
.
├── .devcontainer/          # Konfigurasi environment Codespaces/dev container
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
│   ├── ingest_data.py      # Ingestion data dari API
│   ├── preprocess.py       # Preprocessing dataset
│   ├── train.py            # Training dan MLflow logging
│   ├── app.py              # FastAPI inference service
│   └── evaluate.py         # Evaluasi metrics untuk automation

├── requirements.txt        # Dependensi Python
├── Makefile                # Utility commands proyek
├── README.md               # Dokumentasi proyek
├── LICENSE                 # Lisensi proyek
└── .gitignore
```

Struktur ini membantu menjaga separasi yang jelas antara data, kode, eksperimen, dan artefak model.

---

# Prerequisites

Sebelum menjalankan proyek, pastikan environment berikut tersedia:

- Python 3.11 untuk development dan automation lokal.
- Docker Desktop atau Docker Engine untuk menjalankan Docker Compose di mesin lokal.
- Git untuk cloning repositori dan pengelolaan branch.
- DVC untuk versioning dataset jika ingin sinkronisasi data.

Catatan penting: GitHub Codespaces tetap dapat dipakai untuk development dan editing kode, tetapi orkestrasi Docker Compose dijalankan di environment lokal karena Docker daemon tidak tersedia di Codespaces pada setup ini.

---

# Local Setup

Bagian ini menjelaskan setup development dasar di lokal atau Codespaces sebelum menjalankan orkestrasi Docker.

## 1. Clone Repository

```bash
git clone <repository-url>
cd MLOps-AQI-Classification
```

## 2. Buat Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate
```

Di Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

## 3. Install Dependensi

```bash
pip install -r requirements.txt
```

## 4. Verifikasi Environment

```bash
python test.py
```

Jika berhasil, environment dasar proyek siap digunakan untuk development.

---

# Menjalankan Proyek dengan GitHub Codespaces

Repositori ini telah dikonfigurasi untuk mendukung pengembangan menggunakan GitHub Codespaces, sehingga environment tetap konsisten saat menulis atau mereview kode.

Codespaces cocok untuk:

- membaca dan mengedit source code
- menjalankan skrip Python ringan
- melakukan review perubahan dan validasi logika pipeline

Untuk Docker Compose orchestration, gunakan mesin lokal dengan Docker Desktop atau Docker Engine.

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

Section ini bersifat development-oriented. Untuk menjalankan layanan ML yang saling berkomunikasi, lihat bagian Running with Docker Compose di bawah.

---

# Running with Docker Compose

Bagian ini menjelaskan cara menjalankan sistem secara lokal menggunakan Docker Compose. Orkestrasi ini menjalankan dua service utama:

- `api-service`: FastAPI inference service di port 8000
- `mlflow-server`: MLflow tracking server di port 5000

Kedua container terhubung melalui custom bridge network `mlops-network` dan menggunakan volume persistence untuk menyimpan artefak model serta metadata MLflow.

## Menjalankan Service

```bash
docker compose up -d
docker compose ps
docker compose down
```

## Arsitektur Orkestrasi

Service `api-service` menggunakan `mlflow-server` sebagai tracking backend. Jika registry tidak tersedia, API akan memuat model dari artifact lokal MLflow yang tersedia di `mlruns/` agar inference tetap stabil di environment lokal.

## Service Ports

- `http://localhost:8000` untuk FastAPI API
- `http://localhost:5000` untuk MLflow tracking UI dan server

## API Testing

Setelah container berjalan, test endpoint inference dapat dilakukan lewat browser atau curl:

```bash
curl -X POST http://localhost:8000/predict \
        -H "Content-Type: application/json" \
        -d '{
                "pm2_5": 12.5,
                "pm10": 24.0,
                "co": 0.2,
                "no2": 8.1,
                "o3": 18.3,
                "temperature": 29.4,
                "humidity": 67.0,
                "pressure": 1012.0,
                "wind_speed": 3.2,
                "location": "Jakarta"
        }'
```

Dokumentasi Swagger juga tersedia di:

```text
http://localhost:8000/docs
```

## MLflow Access

MLflow digunakan untuk experiment tracking dan penyimpanan model artifact.

- Tracking server: `http://localhost:5000`
- Model logging dilakukan saat training melalui `src/train.py`
- Artifact model dapat dimuat kembali oleh `src/app.py` dari `mlruns/` jika registry belum siap

## Docker Compose Notes

- Gunakan `docker compose down` untuk menghentikan service.
- Gunakan `docker compose up -d` untuk menjalankan kembali stack di background.
- Gunakan `docker compose ps` untuk memeriksa status container.

---

# GitHub Actions Automation

Proyek ini juga memiliki automation pipeline berbasis GitHub Actions untuk menjaga kualitas kode dan kesiapan model.

Automation yang dijalankan meliputi:

- install dependency dari `requirements.txt`
- menjalankan test pipeline
- menjalankan training model
- menjalankan evaluasi model berdasarkan `metrics.json`
- menjalankan placeholder registry step untuk tahap staging

Workflow ini membantu memastikan bahwa perubahan pada branch automation tetap konsisten sebelum diintegrasikan ke branch utama.

---

# Data Ingestion & Preprocessing Pipeline

Pada tahap ini, sistem mengimplementasikan pipeline awal untuk pengambilan data dinamis (data ingestion) serta prapemrosesan data (preprocessing) menggunakan OpenWeather API.

## 1. Data Ingestion

Skrip `src/ingest_data.py` digunakan untuk mengambil data kualitas udara dan cuaca secara real-time dari OpenWeather API.

Proses yang dilakukan:

- Mengambil data dari:
  - Air Pollution API
  - Current Weather API
- Menyimpan data mentah dalam format JSON
- Menambahkan timestamp pada nama file untuk mencegah overwrite data

Jalankan perintah berikut:

```bash
python src/ingest_data.py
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

Skrip `src/preprocess.py` digunakan untuk memproses data mentah menjadi dataset terstruktur.

Proses yang dilakukan:

- Membaca file JSON terbaru dari folder `data/raw/`
- Melakukan parsing dan flattening struktur JSON
- Menggabungkan data kualitas udara dan cuaca
- Membersihkan dan memilih fitur yang relevan
- Mengubah data menjadi format tabular (CSV)

Jalankan perintah berikut:

```bash
python src/preprocess.py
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

Pada proyek ini, DVC berperan untuk:

- melacak dataset mentah dan interim
- menjaga reproducibility saat dataset berubah
- memisahkan metadata data dari file data yang berukuran besar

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

Jika data diperbarui, jalankan kembali preprocessing lalu simpan perubahan data terkait melalui DVC agar pipeline tetap konsisten.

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

# MLflow Experiment Tracking

MLflow digunakan pada tahap training untuk menyimpan parameter, metrics, dan model artifact.

Pada project ini:

- `src/train.py` menjalankan training beberapa konfigurasi model.
- Accuracy dan F1 score dicatat ke `metrics.json` dan juga dilog ke MLflow.
- Model terlatih disimpan sebagai artifact MLflow di `mlruns/`.
- `src/app.py` menggunakan tracking URI lokal service MLflow saat runtime container.

Pendekatan ini memudahkan perbandingan eksperimen dan mempermudah pengambilan kembali model yang sudah dilatih.

---

# Inference API

Inference API dibangun menggunakan FastAPI agar mudah diakses dan cepat diuji.

Endpoint yang tersedia:

- `GET /` untuk health check sederhana
- `POST /predict` untuk menjalankan prediksi AQI risk classification

Request inference menerima JSON dengan field berikut:

- `pm2_5`
- `pm10`
- `co`
- `no2`
- `o3`
- `temperature`
- `humidity`
- `pressure`
- `wind_speed`
- `location`

Response prediksi dikembalikan sebagai integer JSON response. Saat registry belum tersedia di container, aplikasi memakai model artifact lokal di `mlruns/` agar inference tetap berjalan.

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

# Ringkasan Deployment Lokal

Untuk penggunaan harian, alur yang direkomendasikan adalah:

1. Kembangkan dan uji kode di Codespaces atau environment Python lokal.
2. Jalankan training dan logging model melalui MLflow.
3. Jalankan Docker Compose di mesin lokal untuk memulai `mlflow-server` dan `api-service`.
4. Gunakan `http://localhost:8000/docs` atau `POST /predict` untuk verifikasi inference.
5. Pantau eksperimen dan artifacts melalui MLflow di `http://localhost:5000`.

---

# MLflow Model Registry dan Model Serving

Model hasil training didaftarkan ke MLflow Model Registry dengan nama:

```text
aqi-classifier
```

Versi model yang dipilih untuk serving diberikan alias:

```text
@production
```

Model dapat dijalankan sebagai REST API menggunakan MLflow Models.

## Menjalankan Model Serving

Pastikan MLflow Tracking Server telah berjalan.

```powershell
$env:MLFLOW_TRACKING_URI="http://localhost:5000"
```

Kemudian jalankan:

```bash
mlflow models serve -m "models:/aqi-classifier@production" -p 5001 --no-conda
```

Endpoint prediksi tersedia pada:

```text
http://localhost:5001/invocations
```

Contoh payload:

```json
{
  "dataframe_records": [
    {
      "pm2_5": 3.14,
      "pm10": 3.54,
      "co": 94.31,
      "no2": 0.34,
      "o3": 3.98,
      "temperature": 298.26,
      "humidity": 91,
      "pressure": 1010,
      "wind_speed": 0.89,
      "location": "Balikpapan"
    }
  ]
}
```
---

# Horizontal Scaling

Untuk mensimulasikan penanganan beban kerja yang lebih tinggi, layanan model serving dapat dijalankan dalam beberapa replika menggunakan Docker Compose.

Menjalankan tiga replika:

```bash
docker compose up -d --scale model-serving=3
```

Verifikasi replika:

```bash
docker compose ps
```

Output akan menampilkan beberapa instance model serving, misalnya:

```text
model-serving-1
model-serving-2
model-serving-3
```

Pendekatan ini mensimulasikan horizontal scaling pada layanan inferensi sehingga model dapat dilayani oleh beberapa instance secara paralel.

---

# Continuous Training (CT)

Proyek ini mengimplementasikan mekanisme **Continuous Training (CT)** menggunakan GitHub Actions untuk mensimulasikan retraining model secara otomatis berdasarkan kondisi tertentu.

## Trigger Retraining

Saat ini terdapat dua skenario pemicu retraining:

### 1. Performance-Based Trigger

Retraining dijalankan apabila nilai akurasi model berada di bawah ambang batas yang telah ditentukan.

```python
THRESHOLD = 0.95
```

Pada implementasi saat ini, nilai threshold sengaja ditetapkan lebih tinggi dari performa model Production untuk keperluan simulasi dan demonstrasi mekanisme Continuous Training. Dalam lingkungan produksi, nilai threshold sebaiknya ditentukan berdasarkan kebutuhan bisnis dan Service Level Objective (SLO) yang berlaku.

### 2. Schedule-Based Trigger

Retraining dapat dijalankan secara otomatis berdasarkan jadwal menggunakan GitHub Actions.

Untuk keperluan demonstrasi digunakan konfigurasi:

```yaml
schedule:
  - cron: "*/5 * * * *"
```

yang menjalankan workflow setiap 5 menit. Pada implementasi produksi, jadwal dapat diubah menjadi mingguan atau bulanan sesuai frekuensi masuknya data baru.

## Evaluasi dan Promosi Model

Setelah retraining selesai, sistem akan:

1. Mengevaluasi performa model kandidat.
2. Mengambil performa model Production saat ini dari MLflow Model Registry.
3. Membandingkan kedua performa tersebut.
4. Memberikan keputusan promosi atau penolakan.

Model baru hanya akan dipromosikan apabila memiliki performa yang lebih baik dibandingkan model Production yang sedang aktif. Mekanisme ini bertujuan untuk mencegah penurunan kualitas model akibat retraining yang menghasilkan performa lebih rendah.

Workflow Continuous Training tersedia pada:

```text
.github/workflows/continuous-training.yml
```

---

# Status Proyek

Saat ini proyek telah mengimplementasikan:

- Data ingestion dan preprocessing.
- Experiment tracking menggunakan MLflow.
- Dataset versioning menggunakan DVC.
- Model Registry dan versioning model menggunakan MLflow.
- GitHub Actions untuk automation pipeline (CI).
- Docker Compose orchestration.
- MLflow Model Serving.
- Simulasi horizontal scaling menggunakan beberapa replika container.
- Monitoring dan observability menggunakan Prometheus, Grafana, dan cAdvisor.
- Eksposur metrik layanan melalui endpoint `/metrics`.
- Dashboard monitoring untuk throughput, latency, CPU usage, memory usage, dan distribusi prediksi.
- Continuous Training (CT) menggunakan GitHub Actions.
- Mekanisme retraining berbasis threshold performa dan jadwal otomatis.
- Evaluasi komparatif antara model kandidat dan model Production.

Pengembangan lanjutan:

- Implementasi data drift detection yang lebih komprehensif.
- Otomatisasi promosi model secara penuh pada MLflow Registry.
- Integrasi alert Grafana/Prometheus ke pipeline retraining.
- Deployment ke lingkungan cloud atau server produksi.
- Monitoring kualitas data dan model secara real-time.

---

# Lisensi

Proyek ini menggunakan lisensi MIT License.

---

# Penulis

Made Deva Wikananda Putra  
Program Studi Teknik Informatika