# Line Chart Project - Network Speed Visualization

Proyek ini membuat visualisasi line chart dari data speed network testing menggunakan Python dan Bokeh library.

## 📋 Spesifikasi

Proyek ini memenuhi spesifikasi berikut:
- ✅ Memiliki judul chart
- ✅ Memiliki label x-axis "DATE TIME"
- ✅ Memiliki label y-axis "Speed (Mbps)"
- ✅ Menampilkan informasi waktu di x-axis
- ✅ Setiap jam hanya terdiri 1 data speed

## 🛠️ Persyaratan Sistem

- Python 3.7 atau lebih baru
- pip (Python package installer)
- Browser web (untuk menampilkan hasil chart)

## 📦 Instalasi

### 1. Clone atau Download Proyek
```bash
# Jika menggunakan Git
git clone <repository-url>
cd line_chart_project

# Atau download dan extract ke folder line_chart_project
```

### 2. Buat Virtual Environment (Disarankan)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install bokeh pandas
```

Atau menggunakan requirements file:
```bash
pip install -r requirements.txt
```

## 📁 Struktur Proyek

```
line_chart_project/
├── venv/                      # Virtual environment (akan dibuat setelah setup)
├── chart_solution.py          # Script utama
├── soal_chart_bokeh.txt      # File data input (harus disediakan)
├── speed_chart.html          # Output chart (akan dibuat setelah run)
├── requirements.txt          # Daftar dependencies
└── README.md                 # File ini
```

## 🚀 Cara Menjalankan

### 1. Persiapkan File Data
Pastikan file `soal_chart_bokeh.txt` ada di direktori root proyek. File ini harus berisi data iperf dengan format:

```
Timestamp: 2024-07-30 10:23:42
Connecting to host 10.0.8.235, port 5201
[  5] local 10.0.8.230 port 49996 connected to 10.0.8.235 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
...
[  5]   0.00-10.00  sec  1.13 MBytes   949 Kbits/sec    0             sender
...
========================================
```

### 2. Jalankan Script
```bash
python chart_solution.py
```

### 3. Lihat Hasil
- File `speed_chart.html` akan dibuat di direktori yang sama
- Chart akan otomatis terbuka di browser default
- Jika tidak terbuka otomatis, buka file `speed_chart.html` secara manual

## 📊 Output

Script akan menghasilkan:
1. **Console output**: Informasi parsing data dan status
2. **HTML file**: Interactive line chart yang dapat dibuka di browser
3. **Chart features**:
   - Interactive hover tooltips
   - Zoomable and pannable
   - Professional grid layout
   - Date/time formatted x-axis

## 🔧 Troubleshooting

### Error: File tidak ditemukan
```
File soal_chart_bokeh.txt tidak ditemukan!
```
**Solusi**: Pastikan file data ada di direktori yang sama dengan `chart_solution.py`

### Error: Module tidak ditemukan
```
ModuleNotFoundError: No module named 'bokeh'
```
**Solusi**: 
1. Aktifkan virtual environment
2. Install dependencies: `pip install bokeh pandas`

### Error: Tidak ada data yang diparsing
```
Tidak ada data yang berhasil diparsing!
```
**Solusi**: 
1. Periksa format file data
2. Pastikan ada baris dengan kata "sender" dan unit "Mbits/sec" atau "Kbits/sec"
3. Periksa format timestamp: `YYYY-MM-DD HH:MM:SS`

### Chart tidak terbuka otomatis
**Solusi**: Buka file `speed_chart.html` secara manual di browser

## 📈 Features

### Parsing Data
- Support format Mbits/sec dan Kbits/sec
- Otomatis konversi Kbits ke Mbits
- Filtering data per jam (mengambil data pertama di setiap jam)
- Error handling yang robust

### Visualisasi
- Line chart dengan points
- Interactive hover tooltips
- Grid layout yang detail
- Professional styling
- Responsive datetime formatting

## 🧪 Testing

Untuk memastikan script bekerja dengan benar, jalankan dengan data contoh:
```bash
python chart_solution.py
```

Output yang diharapkan:
```
Membaca dan parsing data...
Data berhasil diparsing: 2024-07-30 10:23:42 -> 0.949 Mbps
Data berhasil diparsing: 2024-07-30 11:23:53 -> 81.5 Mbps
Data berhasil diparsing: 5 entries
Filtering data per jam...
Data setelah filtering per jam: 5 entries
Membuat line chart...
Chart berhasil dibuat dan disimpan sebagai speed_chart.html
```

## 🤝 Contributing

1. Fork proyek ini
2. Buat branch feature (`git checkout -b feature/improvement`)
3. Commit perubahan (`git commit -am 'Add improvement'`)
4. Push ke branch (`git push origin feature/improvement`)
5. Buat Pull Request

## 📝 License

Proyek ini dibuat oleh Github User Hanzein untuk keperluan programming test PT Ciheul Teknologi Indonesia.

## 📞 Support

Jika mengalami masalah atau membutuhkan bantuan, silakan hubungi developer atau buat issue di repository ini.

---

**Selamat Mencoba! 🚀**