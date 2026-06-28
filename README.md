# 📡 Python Packet Sniffer

Alat penyadapan paket jaringan berbasis Python yang dirancang untuk tujuan **pendidikan dan analisis jaringan**. Program ini menangkap paket data yang berjalan di antarmuka jaringan secara real-time, lalu menyimpannya dalam format `.pcap` untuk dianalisis lebih lanjut menggunakan Wireshark.

> ⚠️ **Peringatan Penggunaan:** Tool ini dibuat **semata-mata untuk keperluan edukasi dan riset jaringan**. Penggunaan untuk memantau lalu lintas jaringan tanpa izin adalah tindakan ilegal dan tidak etis. Pastikan Anda hanya menggunakannya pada jaringan yang Anda miliki atau yang telah mendapatkan izin eksplisit.

---

## 🎯 Tujuan

Proyek ini bertujuan untuk:

- **Memahami Arsitektur Protokol Jaringan** — Mempelajari secara langsung bagaimana paket data dikirim, diterima, dan diurai berdasarkan lapisan model jaringan (OSI / TCP/IP).
- **Visualisasi Data Jaringan** — Menampilkan informasi paket secara terstruktur dan berwarna di terminal.
- **Ekspor ke Wireshark** — Menyimpan hasil tangkapan ke file `.pcap` agar bisa dianalisis secara mendalam menggunakan Wireshark.

---

## 🧩 Prasyarat

Pastikan perangkat Anda telah menginstal berikut sebelum menjalankan program:

| Prasyarat | Versi Minimum | Keterangan |
|-----------|---------------|------------|
| [Python](https://www.python.org/downloads/) | 3.0+ | Runtime utama program |
| [Wireshark](https://www.wireshark.org/download.html) | Terbaru | Untuk membuka dan menganalisis file `.pcap` |

---

## 📦 Library yang Digunakan

Program ini menggunakan beberapa library pihak ketiga berikut:

| Library | Fungsi |
|---------|--------|
| [`scapy`](https://scapy.net/) | Engine utama untuk menangkap dan mengurai paket jaringan |
| [`colorama`](https://pypi.org/project/colorama/) | Memberikan warna pada output terminal agar mudah dibaca |
| [`argparse`](https://docs.python.org/3/library/argparse.html) | Mengelola argumen yang diberikan saat menjalankan program via CLI |

> 📝 `datetime` dan `sys` adalah bagian dari **Python Standard Library** dan tidak perlu diinstal secara terpisah.

---

## ⚙️ Instalasi

### 1. Clone atau unduh repositori ini

```bash
git clone https://github.com/username/packet-sniffer.git
cd packet-sniffer
```

### 2. (Opsional) Buat virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3. Install dependensi

```bash
pip install scapy colorama
```

---

## 🚀 Cara Menjalankan

Program dijalankan melalui command line. Beberapa argumen tersedia untuk mengkustomisasi sesi penangkapan paket.

### Contoh penggunaan dasar

```bash
# Linux / macOS (memerlukan hak akses root)
sudo python sniffer.py

# Windows (jalankan terminal sebagai Administrator)
python sniffer.py
```

### Contoh dengan argumen

```bash
# Menentukan interface dan jumlah paket yang ditangkap
sudo python sniffer.py -i eth0 -c 100

# Menyimpan output ke file .pcap tertentu
sudo python sniffer.py -i eth0 -o hasil_capture.pcap
```

> 💡 **Tips:** Di Linux/macOS, Scapy memerlukan hak akses **root/superuser** untuk menangkap paket mentah. Di Windows, jalankan terminal sebagai **Administrator**.

---

## 🔄 Cara Kerja

```
[ Jaringan ] 
     │
     ▼
[ Scapy menyadap paket secara real-time ]
     │
     ▼
[ Paket diurai & ditampilkan di terminal (dengan warna via Colorama) ]
     │
     ▼
[ Program dihentikan (Ctrl+C) ]
     │
     ▼
[ Hasil disimpan sebagai file .pcap ]
     │
     ▼
[ File dibuka & dianalisis di Wireshark ]
```

1. Program mulai mendengarkan antarmuka jaringan yang ditentukan.
2. Setiap paket yang lewat ditangkap dan diurai berdasarkan protokolnya (Ethernet, IP, TCP/UDP, dll.).
3. Informasi ditampilkan secara real-time di terminal dengan kode warna untuk memudahkan pembacaan.
4. Ketika program dihentikan (`Ctrl+C`), semua paket yang tertangkap disimpan ke file `.pcap`.
5. File `.pcap` dapat dibuka di **Wireshark** untuk analisis mendalam.

---

## 📂 Struktur File

```
packet-sniffer/
│
├── sniffer.py          # File utama program
├── requirements.txt    # Daftar dependensi library
├── README.md           # Dokumentasi proyek ini
└── output/             # Folder tempat file .pcap tersimpan (dibuat otomatis)
```

---

## 📊 Menganalisis File .pcap di Wireshark

Setelah program menghasilkan file `.pcap`:

1. Buka **Wireshark**.
2. Pilih menu `File` → `Open`.
3. Navigasi ke file `.pcap` yang dihasilkan.
4. Gunakan fitur **filter** Wireshark untuk menyaring paket, contoh:
   - `tcp` → hanya tampilkan paket TCP
   - `ip.addr == 192.168.1.1` → filter berdasarkan IP tertentu
   - `http` → hanya paket HTTP

---

## 🛡️ Disclaimer

Proyek ini dibuat untuk **keperluan akademis dan edukasi** dalam mata kuliah Kriptografi dan Keamanan Jaringan. Penggunaan tool ini untuk memantau, mencegat, atau menganalisis lalu lintas jaringan orang lain **tanpa izin adalah tindakan ilegal** dan melanggar privasi. Penulis tidak bertanggung jawab atas penyalahgunaan alat ini.

---

## 👥 Tim Pengembang

**Kelompok 5** — Universitas Bina Sarana Informatika (UBSI)  
Mata Kuliah: Kriptografi  
Dosen Pembimbing: Desmulyati, ST, M.Kom

---

## 📄 Lisensi

Proyek ini dibuat untuk tujuan edukasi. Silakan gunakan dan modifikasi sesuai kebutuhan pembelajaran Anda.
