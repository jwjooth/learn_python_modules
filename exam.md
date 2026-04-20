# UJIAN AKHIR SEMESTER
## Python Modules - Final Assessment

**Instruktur:** Prof. Claude AI  
**Tanggal Ujian:** Semester 2, 2024  
**Durasi:** Unlimited  
**Sifat Ujian:** Tertutup (No Copy-Paste)  
**Metode Pengumpulan:** Buat file `.py` untuk setiap soal + struktur folder jika ada  

---

## PERATURAN UJIAN

1. **Tuliskan jawaban Anda dalam bentuk file Python (.py)** dengan nama sesuai soal
2. **Kode harus dapat dijalankan tanpa error** dan memberikan output yang sesuai requirement
3. **Built-in standard library saja** - jangan gunakan external packages kecuali yang diajarkan
4. **Beri komentar pada kode Anda** untuk menjelaskan logic yang kompleks
5. **Test kode Anda terlebih dahulu** sebelum dikumpulkan
6. **Ketentuan Kelulusan:** Minimal 70/100 untuk lanjut ke course berikutnya
7. **Jika ada struktur folder/package, sertakan semua file** dalam submission

---

## BAGIAN 1: SOAL MUDAH (5 Soal × 5 Poin = 25 Poin)

### **Soal 1: Import Module Standard Library - Math**

Buat program yang menggunakan module `math` untuk melakukan berbagai operasi matematika.

**Requirement:**
- Import module `math`
- Terima input 2 angka dari user
- Hitung dan tampilkan:
  - Square root dari angka pertama
  - Pangkat angka pertama dengan angka kedua
  - Nilai absolut dari selisih kedua angka
  - Pembulatan ke atas (ceil) dari pembagian kedua angka
  - Nilai konstanta PI dan E dari module math
- Format output harus jelas dengan label

**Input Contoh:**
```
Masukkan angka 1: 16
Masukkan angka 2: 3
```

**Output Contoh:**
```
=== OPERASI MATEMATIKA ===
Angka 1: 16, Angka 2: 3

Square root 16: 4.0
16 pangkat 3: 4096
Selisih absolut: 13
Pembulatan ke atas 16/3: 6
Nilai PI: 3.14159...
Nilai E: 2.71828...
```

**File:** `soal_1_math_module.py`

---

### **Soal 2: Import Module Standard Library - Random**

Buat program permainan sederhana yang menggunakan module `random`.

**Requirement:**
- Import module `random`
- Program memilih 5 angka random antara 1-100
- User diminta menebak salah satu angka yang dipilih
- Tampilkan apakah tebakan benar atau salah
- Gunakan `random.choice()` untuk memilih salah satu angka dari list
- User bisa bermain lagi atau keluar

**Input/Output Contoh:**
```
=== PERMAINAN TEBAK ANGKA ===
Saya memilih 5 angka antara 1-100

Tebak salah satu angka (1-100): 45
Angka yang saya pilih: [23, 45, 67, 89, 12]
✓ BENAR! 45 ada dalam list!

Mainkan lagi? (y/n): n
```

**File:** `soal_2_random_module.py`

---

### **Soal 3: Import Module Standard Library - Datetime**

Buat program untuk menampilkan informasi tanggal dan waktu.

**Requirement:**
- Import module `datetime`
- Tampilkan tanggal dan waktu saat ini
- Hitung umur user berdasarkan tanggal lahir yang diinput
- Tampilkan hari apa hari ini dalam bahasa Indonesia
- Hitung berapa hari lagi sampai ulang tahun user
- Format output harus jelas dan mudah dibaca

**Input Contoh:**
```
Masukkan tanggal lahir (DD-MM-YYYY): 15-06-2000
```

**Output Contoh:**
```
=== INFORMASI TANGGAL DAN WAKTU ===
Tanggal dan Waktu Saat Ini: 15/04/2026 14:30:45
Hari Ini: Selasa

Tanggal Lahir: 15-06-2000
Umur Anda: 25 tahun
Hari Ulang Tahun Berikutnya: 15 Juni 2027
Hari Lagi Sampai Ulang Tahun: 92 hari
```

**File:** `soal_3_datetime_module.py`

---

### **Soal 4: Membuat Module Sendiri - Fungsi Utilitas**

Buat module bernama `utilitas.py` yang berisi beberapa function, kemudian gunakan di file `main_soal_4.py`.

**Requirement - utilitas.py:**
- Function `pembilang_karakter(text)` → mengembalikan jumlah karakter
- Function `pembilang_kata(text)` → mengembalikan jumlah kata
- Function `pembilang_kalimat(text)` → mengembalikan jumlah kalimat
- Function `text_terbalik(text)` → mengembalikan text yang dibalik
- Setiap function harus memiliki docstring yang jelas

**Requirement - main_soal_4.py:**
- Import module `utilitas`
- Minta input teks panjang dari user
- Gunakan semua function dari module utilitas
- Tampilkan hasil analisis

**Output Contoh:**
```
=== ANALISIS TEKS ===
Teks Input: Halo dunia! Ini adalah teks contoh. Silakan analisis.

Jumlah Karakter: 52
Jumlah Kata: 9
Jumlah Kalimat: 3
Teks Terbalik: .isilanA naklis .hotnoc sket halada ini !aiDun olaH

=== SELESAI ===
```

**File:** 
- `utilitas.py`
- `main_soal_4.py`

---

### **Soal 5: Import dengan Alias - Module OS**

Buat program yang menggunakan module `os` dengan import `as` alias.

**Requirement:**
- Import module `os` dengan alias `operating_system`
- Tampilkan informasi sistem operasi:
  - Nama sistem operasi
  - Direktori kerja saat ini
  - Daftar file di direktori saat ini
  - User yang sedang login
- Gunakan alias dalam memanggil function
- Tambahkan error handling jika diperlukan

**Output Contoh (Windows):**
```
=== INFORMASI SISTEM OPERASI ===
Sistem Operasi: nt (Windows)
Direktori Kerja: C:\Users\Student\Projects
User: Student

=== FILE DI DIREKTORI SAAT INI ===
1. soal_1_math_module.py
2. soal_2_random_module.py
3. soal_3_datetime_module.py
[... file lainnya ...]
Total File: 7
```

**File:** `soal_5_os_module.py`

---

## BAGIAN 2: SOAL MEDIUM (5 Soal × 15 Poin = 75 Poin)

### **Soal 6: Package dengan Multiple Modules - Sistem Nilai Siswa**

Buat package bernama `penilaian_package` yang berisi 3 modules untuk mengelola nilai siswa.

**Requirement - struktur:**
```
penilaian_package/
├── __init__.py
├── kalkulator.py (Modul untuk perhitungan)
├── validasi.py (Modul untuk validasi input)
└── laporan.py (Modul untuk generate laporan)
```

**kalkulator.py:**
- Function `hitung_rata_rata(nilai_list)` → return rata-rata
- Function `hitung_tertinggi(nilai_list)` → return nilai tertinggi
- Function `hitung_terendah(nilai_list)` → return nilai terendah
- Function `hitung_grade(rata_rata)` → return grade (A/B/C/D)

**validasi.py:**
- Function `validasi_nilai(nilai)` → cek 0-100
- Function `validasi_jumlah_siswa(jumlah)` → cek positif
- Setiap function return tuple `(is_valid, pesan_error)`

**laporan.py:**
- Function `buat_laporan(nama_siswa, nilai_list)` → return string laporan terformat
- Function `export_hasil(data)` → print hasil dengan format rapi

**main_soal_6.py:**
- Import dari package `penilaian_package`
- Minta input jumlah siswa
- Untuk setiap siswa, input nama dan 3 nilai ujian
- Gunakan validasi
- Hitung rata-rata, grade, dan statistik
- Generate laporan lengkap

**Output Contoh:**
```
=== SISTEM PENILAIAN SISWA ===
Jumlah Siswa: 3

Siswa 1:
Nama: Andi
Nilai 1: 85
Nilai 2: 90
Nilai 3: 88

... (input untuk siswa 2 dan 3)

=== LAPORAN HASIL PENILAIAN ===

ANDI
Nilai: 85, 90, 88
Rata-rata: 87.67
Grade: A
Status: LULUS

... (laporan siswa lainnya)

STATISTIK KELAS
Rata-rata Kelas: 82.33
Nilai Tertinggi: 87.67 (Andi)
Nilai Terendah: 75.33 (Budi)
```

**File:** 
- `penilaian_package/__init__.py`
- `penilaian_package/kalkulator.py`
- `penilaian_package/validasi.py`
- `penilaian_package/laporan.py`
- `main_soal_6.py`

---

### **Soal 7: Import Berbagai Cara - JSON & File I/O**

Buat program yang menggunakan berbagai cara import dan memanipulasi JSON.

**Requirement:**
- Import: `import json`
- Import: `from datetime import datetime, timedelta`
- Import: `import os`
- Program membuat file konfigurasi dalam format JSON
- Struktur JSON:
  ```json
  {
    "nama_aplikasi": "Aplikasi Penjualan",
    "versi": "1.0.0",
    "dibuat": "2024-04-15",
    "users": [
      {"id": 1, "nama": "Admin", "role": "administrator"},
      {"id": 2, "nama": "Kasir", "role": "cashier"}
    ],
    "settings": {
      "currency": "IDR",
      "timezone": "Asia/Jakarta",
      "format_tanggal": "DD-MM-YYYY"
    }
  }
  ```
- Program harus bisa:
  - Membuat file JSON (jika belum ada)
  - Membaca file JSON
  - Menambah user baru ke JSON
  - Menampilkan semua data dengan format rapi
  - Menghapus user dari JSON
- Gunakan try-except untuk error handling

**Output Contoh:**
```
=== MANAJEMEN KONFIGURASI APLIKASI ===

1. Lihat Konfigurasi
2. Tambah User
3. Hapus User
4. Keluar

Pilih: 1

=== KONFIGURASI SAAT INI ===
Nama Aplikasi: Aplikasi Penjualan
Versi: 1.0.0
Dibuat: 2024-04-15

USER TERDAFTAR:
1. Admin (ID: 1) - Role: administrator
2. Kasir (ID: 2) - Role: cashier

SETTINGS:
- Currency: IDR
- Timezone: Asia/Jakarta
- Format Tanggal: DD-MM-YYYY
```

**File:** `soal_7_json_file_io.py`

---

### **Soal 8: Module dengan Pattern `__name__ == "__main__"` - Dual Mode**

Buat module yang bisa dijalankan sendiri dan juga di-import.

**Requirement - modul `statistik_sederhana.py`:**
- Function `hitung_mean(data)` → rata-rata
- Function `hitung_median(data)` → nilai tengah
- Function `hitung_modus(data)` → nilai paling sering
- Function `hitung_std_dev(data)` → standar deviasi (manual, tanpa numpy)
- Jika file dijalankan langsung: demo dengan sample data
- Jika di-import: hanya function saja yang tersedia
- Gunakan `if __name__ == "__main__":`

**Requirement - main_soal_8.py:**
- Import modul `statistik_sederhana`
- Minta input list angka dari user
- Gunakan semua function untuk analisis
- Tampilkan hasil lengkap

**Output Jika Dijalankan Direct:**
```
=== DEMO STATISTIK SEDERHANA ===
Data: [2, 4, 4, 4, 5, 5, 7, 9]

Mean: 5.0
Median: 4.5
Modus: 4
Standar Deviasi: 2.14...

(Demo untuk development purposes)
```

**Output Jika Di-import dari main_soal_8.py:**
```
=== KALKULATOR STATISTIK ===
Input data (pisahkan dengan koma): 10,20,30,20,40
Data: [10, 20, 30, 20, 40]

Mean: 24.0
Median: 20
Modus: 20
Standar Deviasi: 10.77...
```

**File:** 
- `statistik_sederhana.py`
- `main_soal_8.py`

---

### **Soal 9: Membuat Package dengan Sub-package - Aplikasi Toko**

Buat package terstruktur untuk sistem toko dengan sub-package.

**Requirement - struktur:**
```
toko_package/
├── __init__.py
├── produk/
│   ├── __init__.py
│   ├── kategori.py (Kelola kategori produk)
│   └── inventori.py (Kelola stok produk)
├── transaksi/
│   ├── __init__.py
│   ├── penjualan.py (Proses penjualan)
│   └── pembayaran.py (Kelola pembayaran)
└── laporan/
    ├── __init__.py
    └── keuangan.py (Laporan keuangan)
```

**Fitur setiap module:**

**kategori.py:**
- Class `Kategori` dengan atribut: id, nama, deskripsi
- Method untuk add, delete, list kategori

**inventori.py:**
- Class `Produk` dengan atribut: id, nama, kategori, harga, stok
- Method untuk update stok, cek stok

**penjualan.py:**
- Class `Penjualan` yang menangani pembelian produk
- Hitung subtotal, diskon, total

**pembayaran.py:**
- Function untuk proses pembayaran
- Validasi jumlah pembayaran vs total

**keuangan.py:**
- Function untuk laporan total penjualan
- Function untuk laporan profit/loss

**main_soal_9.py:**
- Import dari berbagai sub-package
- Menu untuk:
  - Tambah kategori
  - Tambah produk
  - Proses penjualan
  - Lihat laporan keuangan

**File:**
- Seluruh struktur folder `toko_package/` dengan semua modules
- `main_soal_9.py`

---

### **Soal 10: Advanced Import - Module Builtin dengan Fitur Kompleks**

Buat program yang menggunakan multiple standard library modules secara bersamaan.

**Requirement - import modules:**
- `datetime` - untuk timestamp
- `os` - untuk file operations
- `random` - untuk randomisasi
- `json` - untuk penyimpanan data
- `collections` - untuk Counter/defaultdict
- `itertools` - untuk kombinasi/permutasi

**Program: Sistem Undian Berhadiah**
- Buat file JSON berisi daftar peserta (minimal 20 peserta)
- Baca file peserta menggunakan `json` dan `os`
- Buat beberapa kategori hadiah dengan `defaultdict`
- Gunakan `random.choice()` untuk memilih pemenang
- Gunakan `Counter` untuk menghitung frekuensi pemenang per kategori
- Gunakan `itertools.combinations()` untuk membuat kombinasi hadiah alternatif
- Simpan hasil undian ke file JSON dengan timestamp menggunakan `datetime`
- Tampilkan laporan undian dengan statistik

**Output Contoh:**
```
=== SISTEM UNDIAN BERHADIAH ===
File Peserta Dibaca: peserta.json (20 peserta)

KATEGORI HADIAH:
- Grand Prize (1 pemenang): Laptop
- First Prize (3 pemenang): Smartphone
- Second Prize (5 pemenang): Voucher Rp 500.000
- Consolation (11 pemenang): Voucher Rp 100.000

HASIL UNDIAN:
Grand Prize: Andi (ID: 5)
First Prize: 
  1. Budi (ID: 12)
  2. Citra (ID: 18)
  3. Doni (ID: 3)
... (dst)

STATISTIK:
Total Peserta: 20
Peserta Menang: 20
Tingkat Kepuasan: 100%

Hasil Undian Disimpan: undian_2024_04_15_14_30_45.json
```

**File:** `soal_10_advanced_modules.py` + `peserta.json`

---

## BAGIAN 3: SOAL SULIT (5 Soal × 15 Poin = 75 Poin)

### **Soal 11: Custom Module Architecture - Aplikasi Manajemen Database**

Buat sistem manajemen database sederhana dengan module architecture yang proper.

**Requirement - struktur:**
```
database_app/
├── main.py (Entry point)
├── config.py (Konfigurasi)
├── core/
│   ├── __init__.py
│   ├── database.py (Core database operations)
│   └── models.py (Data models/schema)
├── utils/
│   ├── __init__.py
│   ├── validators.py (Input validation)
│   ├── formatters.py (Output formatting)
│   └── exceptions.py (Custom exceptions)
└── data/
    ├── database.json
    └── backup/ (Folder untuk backup)
```

**Fitur:**

**config.py:**
- DB_PATH: path ke database
- BACKUP_PATH: path backup
- MAX_RECORDS: limit record
- VERSION: versi aplikasi

**models.py:**
- Class `User` dengan atribut: id, nama, email, telepon, alamat, tgl_daftar
- Class `Produk` dengan atribut: id, nama, kategori, harga, stok
- Setiap class punya method `to_dict()` dan `from_dict()`

**database.py:**
- Class `Database` yang handle:
  - `load_data()` - baca dari JSON
  - `save_data()` - simpan ke JSON
  - `backup()` - buat backup
  - `add_record(record_type, data)` - tambah record
  - `delete_record(record_type, id)` - hapus record
  - `update_record(record_type, id, data)` - update record
  - `search(record_type, keyword)` - cari record
  - `get_all(record_type)` - ambil semua record
  - `get_by_id(record_type, id)` - ambil by ID

**validators.py:**
- Function `validate_email(email)` 
- Function `validate_phone(phone)`
- Function `validate_price(price)`
- Return tuple `(is_valid, error_message)`

**formatters.py:**
- Function `format_currency(amount)` - format Rp
- Function `format_table(data)` - format sebagai tabel
- Function `format_date(date)` - format tanggal Indonesia

**main.py:**
- Menu interaktif dengan CRUD operations
- Input validation menggunakan validators
- Output formatting menggunakan formatters
- Error handling dengan custom exceptions
- Backup functionality

**Fitur Program:**
```
=== APLIKASI MANAJEMEN DATABASE ===

MENU UTAMA:
1. Manajemen User
2. Manajemen Produk
3. Cari Data
4. Backup Database
5. Lihat Statistik
6. Keluar

Pilih: 1

=== MANAJEMEN USER ===
1. Tambah User
2. Lihat User
3. Update User
4. Hapus User
5. Kembali

... (CRUD operations dengan validation & formatting)
```

**File:** Seluruh struktur folder dengan semua modules

---

### **Soal 12: Module Optimization - Performance & Best Practices**

Buat program analisis performa dan best practices dalam penggunaan modules.

**Requirement:**

**utils/performance.py:**
- Function `measure_execution_time(func)` - decorator untuk ukur waktu eksekusi
- Function `memory_usage(func)` - decorator untuk ukur memory usage
- Function `retry_on_error(max_attempts)` - decorator untuk retry
- Function `cache_result(func)` - decorator simple caching

**utils/logging_module.py:**
- Custom logger class dengan file writing
- Log levels: DEBUG, INFO, WARNING, ERROR, CRITICAL
- Format log: `[TIMESTAMP] [LEVEL] [MODULE] Message`

**data_processor.py:**
- Function `process_large_file(filename)` - dengan performance measurement
- Function `calculate_complex_stats(data)` - dengan caching
- Function `fetch_data_with_retry(url)` - dengan retry decorator
- Semua function harus menggunakan logging

**main_soal_12.py:**
- Import semua modules
- Jalankan operations dengan performance tracking
- Tampilkan:
  - Execution time
  - Memory usage
  - Cache hits/miss
  - Log output
- Generate performance report

**Output Contoh:**
```
=== PERFORMANCE ANALYSIS REPORT ===

Operation: process_large_file
Status: SUCCESS
Execution Time: 2.345 seconds
Memory Usage: 45.67 MB
Cache Hits: 5
Cache Miss: 2

Operation: calculate_complex_stats
Status: SUCCESS
Execution Time: 1.234 seconds
Retry Attempts: 0 (Success on first try)

=== LOG SUMMARY ===
Total Log Entries: 15
INFO: 8
WARNING: 5
ERROR: 2

=== TIMESTAMP STATISTICS ===
Slowest Operation: process_large_file (2.345s)
Fastest Operation: calculate_complex_stats (1.234s)
Average Execution Time: 1.79s
```

**File:**
- `utils/performance.py`
- `utils/logging_module.py`
- `data_processor.py`
- `main_soal_12.py`

---

### **Soal 13: Package Installation Simulation - Manual Dependency Management**

Buat sistem simulasi manajemen dependencies seperti pip, tanpa menggunakan pip sesungguhnya.

**Requirement - struktur:**
```
package_manager/
├── main.py (Interface)
├── core/
│   ├── __init__.py
│   ├── package_manager.py
│   ├── dependency_resolver.py
│   └── version_control.py
└── packages_db/ (Database package)
    ├── packages.json
    └── installed_packages.json
```

**packages.json (Database):**
```json
{
  "packages": [
    {
      "name": "requests",
      "version": "2.32.5",
      "dependencies": ["certifi", "charset-normalizer", "idna", "urllib3"],
      "author": "Kenneth Reitz",
      "size": "62.5 KB",
      "description": "HTTP client library"
    },
    {
      "name": "pandas",
      "version": "2.0.3",
      "dependencies": ["numpy", "python-dateutil", "pytz"],
      "author": "Wes McKinney",
      "size": "15.3 MB",
      "description": "Data manipulation library"
    }
    ... (15+ packages lainnya)
  ]
}
```

**package_manager.py:**
- Class `Package` - represent single package
- Class `PackageManager`:
  - `install(package_name, version)` - install package + dependencies
  - `uninstall(package_name)` - uninstall package
  - `list_installed()` - list semua installed packages
  - `search(keyword)` - cari package
  - `check_compatibility(package1, package2)` - cek kompatibilitas
  - `upgrade(package_name)` - upgrade ke versi terbaru
  - `get_disk_usage()` - hitung total disk yang dipakai

**dependency_resolver.py:**
- Function `resolve_dependencies(package)` - resolve semua dependencies recursively
- Function `detect_conflicts(dependencies)` - deteksi conflict antar packages
- Function `suggest_versions(package)` - suggest best version compatibility

**version_control.py:**
- Function `compare_versions(v1, v2)` - compare 2 versi
- Function `get_latest_version(package)` - get latest version
- Function `is_version_compatible(required, installed)` - check compatibility

**main.py - Menu:**
```
=== PACKAGE MANAGER SIMULATOR ===

1. Install Package
2. Uninstall Package
3. List Installed Packages
4. Search Package
5. Check Compatibility
6. Upgrade Package
7. System Information
8. Keluar

Pilih: 1
Enter package name: requests
Select version (1) 2.32.5 (latest)? [Y/n]: 

Resolving dependencies...
- requests 2.32.5
  ├── certifi 2023.7.22
  ├── charset-normalizer 3.3.2
  ├── idna 3.4
  └── urllib3 2.0.7

Total size: 5.2 MB
Install all? [Y/n]: y

✓ certifi 2023.7.22 installed (150 KB)
✓ charset-normalizer 3.3.2 installed (285 KB)
✓ idna 3.4 installed (62 KB)
✓ urllib3 2.0.7 installed (230 KB)
✓ requests 2.32.5 installed (4.5 MB)

Installation complete! Total: 5.2 MB
```

**File:** Seluruh struktur folder + packages.json

---

### **Soal 14: Real-world Application - Personal Finance Manager**

Buat aplikasi manajemen keuangan pribadi yang menggunakan semua konsep modules yang sudah dipelajari.

**Requirement - struktur:**
```
finance_manager/
├── main.py (Entry point)
├── config.py
├── modules/
│   ├── __init__.py
│   ├── transaction.py (Kelola transaksi)
│   ├── budget.py (Kelola budget)
│   ├── analytics.py (Analisis keuangan)
│   └── export.py (Export laporan)
├── utils/
│   ├── __init__.py
│   ├── validators.py
│   ├── formatters.py
│   ├── exceptions.py
│   └── decorators.py (Performance & logging)
├── data/
│   └── finance.json (Database transaksi)
└── reports/ (Folder untuk export laporan)
```

**Fitur Lengkap:**

**transaction.py:**
- Class `Transaction` dengan atribut: id, tanggal, kategori, jenis (income/expense), jumlah, keterangan
- Method: add, delete, update, list, filter by date, filter by category
- Support multiple currencies dengan conversion

**budget.py:**
- Class `Budget` dengan atribut: kategori, limit, periode (bulanan/tahunan)
- Hitung usage vs limit
- Alert jika mendekati atau melebihi limit
- Method: create, update, delete, check_status

**analytics.py:**
- Function `total_income_month(month)` - total income sebulan
- Function `total_expense_month(month)` - total expense sebulan
- Function `net_income_month(month)` - net income sebulan
- Function `expense_by_category()` - breakdown expense per kategori
- Function `cash_flow_trend(months)` - trend keuangan
- Function `financial_health()` - score kesehatan keuangan (0-100)

**export.py:**
- Function `export_to_json(filename)` - export semua data
- Function `export_to_csv(filename)` - export to CSV
- Function `generate_monthly_report(month, filename)` - laporan bulanan detail
- Function `generate_yearly_report(year, filename)` - laporan tahunan
- Format laporan dengan grafik ASCII

**Fitur Program:**
```
=== PERSONAL FINANCE MANAGER ===
User: John Doe | Current Balance: Rp 50.000.000

MENU UTAMA:
1. Catat Transaksi
2. Lihat Transaksi
3. Manajemen Budget
4. Analisis Keuangan
5. Export Laporan
6. Keluar

Pilih: 3

=== MANAJEMEN BUDGET ===

BUDGET YANG ADA:
1. Makan & Minum (Limit: Rp 5.000.000) - Used: 40% ✓
2. Transportasi (Limit: Rp 2.000.000) - Used: 85% ⚠️
3. Hiburan (Limit: Rp 1.000.000) - Used: 120% ❌ OVER LIMIT

⚠️ ALERT: Kategori Transportasi mendekati limit!
❌ ALERT: Kategori Hiburan sudah melebihi limit!

... (Menu untuk add/edit/delete budget)
```

**Output Laporan Analisis:**
```
=== ANALISIS KEUANGAN APRIL 2024 ===

RINGKASAN BULANAN:
Total Income: Rp 25.000.000
Total Expense: Rp 18.500.000
Net Income: Rp 6.500.000

BREAKDOWN EXPENSE:
┌──────────────────┬──────────┬──────────┐
│ Kategori         │ Jumlah   │ Persen   │
├──────────────────┼──────────┼──────────┤
│ Makan & Minum    │ 7.000.000│ 37.84%   │
│ Transportasi     │ 5.000.000│ 27.03%   │
│ Utilitas         │ 3.500.000│ 18.92%   │
│ Hiburan          │ 2.000.000│ 10.81%   │
│ Lainnya          │ 1.000.000│  5.41%   │
└──────────────────┴──────────┴──────────┘

KESEHATAN KEUANGAN: 82/100 (SANGAT BAIK)
- Expense Ratio: 74% (ideal: 70-80%)
- Savings Rate: 26% (excellent!)
- Budget Compliance: 80%

TREND 3 BULAN TERAKHIR:
Feb: Rp 5.200.000 ↑
Mar: Rp 6.100.000 ↑
Apr: Rp 6.500.000 ↑ (Trend MENINGKAT)

Rekomendasi: Pertahankan savings rate yang tinggi!
```

**File:** Seluruh struktur folder dengan semua modules

---

### **Soal 15: Module Mastery - Mini Framework Development**

Buat mini framework Python sederhana yang mendemonstrasikan penguasaan penuh terhadap modules.

**Requirement - struktur:**
```
mini_web_framework/
├── main.py (Entry point)
├── core/
│   ├── __init__.py
│   ├── app.py (Core framework)
│   ├── router.py (URL routing)
│   ├── request.py (Request handler)
│   └── response.py (Response builder)
├── middleware/
│   ├── __init__.py
│   ├── auth.py (Authentication)
│   ├── logger.py (Request logging)
│   └── error_handler.py (Error handling)
├── models/
│   ├── __init__.py
│   └── user.py (Simple ORM model)
├── utils/
│   ├── __init__.py
│   ├── decorators.py (Custom decorators)
│   ├── validators.py
│   └── helpers.py
└── tests/ (Unit tests)
    ├── __init__.py
    └── test_framework.py
```

**Fitur Framework:**

**app.py:**
- Class `MiniApp` - main app container
- Method `route(path, method)` - decorator untuk define routes
- Method `run(host, port)` - run development server
- Method `add_middleware(middleware)` - register middleware
- Method `handle_request(request)` - process incoming request

**router.py:**
- Class `Router` - handle URL routing
- Support dynamic routes: `/users/<id>/posts/<post_id>`
- Support HTTP methods: GET, POST, PUT, DELETE
- Method `match(path, method)` - match URL to handler
- Method `parse_params(path, route_pattern)` - extract path parameters

**request.py:**
- Class `Request` - represent HTTP request
- Atribut: method, path, headers, body, params, query_string
- Method untuk parse query string

**response.py:**
- Class `Response` - represent HTTP response
- Support JSON responses
- Support HTML responses
- Support status codes

**auth.py (middleware):**
- Decorator `require_auth` - require authentication
- Decorator `require_role(role)` - require specific role
- Function untuk validate token

**logger.py (middleware):**
- Log setiap request-response dengan timestamp
- Log execution time
- Log errors

**decorators.py:**
- `@validate_json` - validate JSON request body
- `@require_method(method)` - validate HTTP method
- `@cache_response(minutes)` - cache response
- `@rate_limit(requests_per_minute)` - rate limiting

**Contoh Aplikasi - Todo API:**
```python
# main.py
from mini_web_framework import MiniApp
from middleware.auth import require_auth
from utils.decorators import validate_json, cache_response

app = MiniApp()

# Data storage
todos = []
users = []

# Routes
@app.route('/api/todos', 'GET')
@cache_response(5)
def get_todos():
    """Get all todos"""
    return Response(todos, status=200)

@app.route('/api/todos/<id>', 'GET')
def get_todo(id):
    """Get specific todo"""
    todo = next((t for t in todos if t['id'] == id), None)
    if not todo:
        return Response({'error': 'Not found'}, status=404)
    return Response(todo, status=200)

@app.route('/api/todos', 'POST')
@require_auth
@validate_json
def create_todo(request):
    """Create new todo"""
    data = request.body
    if not data.get('title'):
        return Response({'error': 'Title required'}, status=400)
    
    todo = {
        'id': len(todos) + 1,
        'title': data['title'],
        'completed': False
    }
    todos.append(todo)
    return Response(todo, status=201)

@app.route('/api/todos/<id>', 'PUT')
@require_auth
@validate_json
def update_todo(id, request):
    """Update todo"""
    todo = next((t for t in todos if t['id'] == id), None)
    if not todo:
        return Response({'error': 'Not found'}, status=404)
    
    todo.update(request.body)
    return Response(todo, status=200)

@app.route('/api/todos/<id>', 'DELETE')
@require_auth
def delete_todo(id):
    """Delete todo"""
    global todos
    todos = [t for t in todos if t['id'] != id]
    return Response({'success': True}, status=204)

if __name__ == '__main__':
    app.run('localhost', 8000)
```

**Output Saat Program Dijalankan:**
```
=== MINI WEB FRAMEWORK ===
Initializing application...

Routes registered:
✓ GET  /api/todos
✓ GET  /api/todos/<id>
✓ POST /api/todos
✓ PUT  /api/todos/<id>
✓ DELETE /api/todos/<id>

Middleware loaded:
✓ Authentication Middleware
✓ Logger Middleware
✓ Error Handler Middleware

Starting development server...
Server running at http://localhost:8000

[2024-04-15 14:30:45] [INFO] GET /api/todos - 200 OK (2.34ms)
[2024-04-15 14:30:47] [INFO] POST /api/todos - 201 CREATED (5.67ms)
[2024-04-15 14:30:49] [WARNING] GET /api/todos/999 - 404 NOT FOUND (1.23ms)
```

**File:** Seluruh struktur folder dengan framework implementation

---

## KRITERIA PENILAIAN

### **Aspek yang Dinilai:**

1. **Module Architecture (35%)**
   - Struktur folder yang tepat
   - Separasi concerns yang jelas
   - Proper use of `__init__.py`
   - Import organization yang baik

2. **Code Quality (25%)**
   - Clean code & readability
   - Proper naming conventions
   - DRY principle
   - Docstrings & comments

3. **Functionality (25%)**
   - Semua requirement terpenuhi
   - Error handling yang robust
   - Edge cases ditangani
   - Output sesuai spesifikasi

4. **Best Practices (15%)**
   - Proper use of modules
   - Efficient imports
   - Memory management
   - Performance consideration

### **Rubrik Penilaian:**

| Skor | Kriteria |
|------|----------|
| 5 | Sempurna - semua aspek excellent, kode production-ready |
| 4 | Baik - hampir sempurna, minor issues |
| 3 | Cukup - sebagian besar requirement terpenuhi |
| 2 | Kurang - banyak issue & incomplete |
| 1 | Sangat Kurang - tidak berfungsi atau incomplete |

---

## PANDUAN PENGUMPULAN

### **Struktur Pengumpulan:**
```
UJIAN_PYTHON_MODULES/
├── soal_1_math_module.py
├── soal_2_random_module.py
├── soal_3_datetime_module.py
├── utilitas.py
├── main_soal_4.py
├── soal_5_os_module.py
├── penilaian_package/
│   ├── __init__.py
│   ├── kalkulator.py
│   ├── validasi.py
│   ├── laporan.py
├── main_soal_6.py
├── soal_7_json_file_io.py
├── statistik_sederhana.py
├── main_soal_8.py
├── toko_package/
│   ├── __init__.py
│   ├── produk/
│   ├── transaksi/
│   └── laporan/
├── main_soal_9.py
├── soal_10_advanced_modules.py
├── peserta.json
├── database_app/ (Struktur folder)
├── utils/ (Soal 12)
├── main_soal_12.py
├── package_manager/ (Struktur folder)
├── packages.json
├── finance_manager/ (Struktur folder)
├── mini_web_framework/ (Struktur folder)
└── README.md (Penjelasan singkat)
```

### **Checklist Sebelum Pengumpulan:**
- [ ] Semua 15 soal sudah dikerjakan
- [ ] Semua file dapat dijalankan tanpa error
- [ ] Output sesuai dengan requirement
- [ ] Ada docstrings/comments yang jelas
- [ ] Struktur folder sudah tepat (untuk soal dengan package)
- [ ] File JSON/data sudah included
- [ ] Tidak ada hardcoding yang tidak perlu
- [ ] Error handling sudah diterapkan
- [ ] Nama file sudah sesuai

---

## SCORING SUMMARY

| Bagian | Jumlah Soal | Poin per Soal | Total Poin |
|--------|-------------|---------------|-----------|
| Mudah | 5 | 5 | 25 |
| Medium | 5 | 15 | 75 |
| Sulit | 5 | 15 | 75 |
| **TOTAL** | **15** | **-** | **175** |

**Konversi ke Nilai 100:**
- Skor ÷ 1.75 = Nilai Akhir

| Skor Total | Nilai Akhir | Grade |
|-----------|-------------|-------|
| 157-175 | 90-100 | A |
| 140-156 | 80-89 | B |
| 122-139 | 70-79 | C |
| < 122 | < 70 | D (TIDAK LULUS) |

---

## CATATAN PENTING

⚠️ **Peserta yang memperoleh nilai < 70 HARUS melakukan remedial** sebelum lanjut ke course berikutnya.

✅ **Peserta yang memperoleh nilai >= 70 DIIZINKAN lanjut ke Python Object-Oriented Programming.**

💡 **Tips Mengerjakan:**
1. Baca setiap soal dengan teliti
2. Pahami requirement dengan baik
3. Buat struktur folder terlebih dahulu (untuk soal dengan package)
4. Test setiap module secara terpisah sebelum integration
5. Gunakan docstrings yang descriptive
6. Jangan overthink - fokus pada requirement
7. Prioritas: functionality > optimization
8. Buat clean, readable code

---

**Good Luck! 🚀**

*Semoga Anda telah menguasai konsep modules dengan mendalam. Modules adalah fondasi untuk membangun aplikasi Python yang scalable dan maintainable!*

---

**Tanggal Ujian:** Semester 2, 2024  
**Dosen Pengampu:** Prof. Claude AI  
**Durasi Pengumpulan:** 2 Minggu
