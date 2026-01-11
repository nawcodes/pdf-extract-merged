# PDF Page Extractor & Merger

**English** | [Bahasa Indonesia](#bahasa-indonesia)

A Python script to extract specific pages from multiple PDF files and merge them into a single PDF document.

## Installation

### Option 1: Using system package manager (Ubuntu/Debian) - **Recommended**

This is the easiest and safest method for Ubuntu/Debian users:

```bash
sudo apt update
sudo apt install python3-pypdf python3-reportlab
```

### Option 2: Using virtual environment (if you get "externally-managed-environment" error)

Modern Ubuntu/Debian systems require virtual environments to prevent breaking system packages:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the script (while venv is activated)
python3 extract_pdf_pages.py

# Deactivate when done
deactivate
```

### Option 3: Using pip with --break-system-packages (NOT recommended)

Only use this if you understand the risks:

```bash
python3 -m pip install -r requirements.txt --break-system-packages
```

### Option 4: For other Linux distributions

```bash
# Fedora/RHEL
sudo dnf install python3-pip
pip install -r requirements.txt

# Arch Linux
sudo pacman -S python-pip python-pypdf python-reportlab
```

## Folder Structure

```
nawextract-py/
├── extract_pdf_pages.py    # Main script
├── requirements.txt         # Dependencies
├── pdf_input/              # Folder for input PDFs (create this folder)
│   ├── file1.pdf
│   ├── file2.pdf
│   └── file3.pdf
└── output/                 # Folder for results (auto-created)
    └── merged-20260111-143025.pdf  # Format: merged-{timestamp}.pdf
```

## Quick Start

After installing dependencies, follow these steps:

```bash
# 1. Navigate to project folder
cd /path/to/nawextract-py

# 2. Create folder for PDF input (if not exists)
mkdir -p pdf_input

# 3. Copy your PDF files to pdf_input/
# Example: cp ~/Documents/chapter*.pdf pdf_input/

# 4. Edit configuration (open with text editor)
nano extract_pdf_pages.py
# or
code extract_pdf_pages.py

# 5. Run the script
python3 extract_pdf_pages.py

# 6. Check results in output/
ls -lh output/
```

## Usage

### 1. Preparation

Create the `pdf_input/` folder and add your PDF files:

```bash
mkdir -p pdf_input
# Copy your PDF files to pdf_input/
# Example: cp chapter*.pdf pdf_input/
```

### 2. Configuration

Edit the `PDF_CONFIG` section in `extract_pdf_pages.py`:

```python
PDF_CONFIG = [
    {"name": "file1.pdf", "pages": "15-18"},  # Extract pages 15-18
    {"name": "file2.pdf", "pages": "3-5"},    # Extract pages 3-5
    {"name": "file3.pdf", "pages": "10-10"},  # Extract page 10 only
]
```

**Page format:**
- `"15-18"` = pages 15 to 18
- `"10-10"` = page 10 only
- `"1-100"` = pages 1 to 100

**Real configuration example:**
```python
PDF_CONFIG = [
    {"name": "chapter3.pdf", "pages": "14-17"},
    {"name": "chapter4.pdf", "pages": "18-20"},
    {"name": "chapter5.pdf", "pages": "23-28"},
    # ... etc
]
```

### 3. Run the Script

```bash
python3 extract_pdf_pages.py
```

### 4. Output

The result will be saved in `output/` with the filename format:
- `merged-YYYYMMDD-HHMMSS.pdf`
- Example: `merged-20260111-143025.pdf`

Each time you run the script, it will create a new file with a unique timestamp.

## Features

- File not found validation
- Page out of range validation
- Robust error handling
- Clear progress output
- Easy to configure
- **Auto separator pages**: Automatically inserts a blank page with the filename after each PDF section for easy identification

## Example Output

```
============================================================
PDF Page Extractor & Merger
============================================================

Processing: file1.pdf (pages 15-18)
  ✓ Successfully extracted 4 page(s)
  ✓ Added separator page for 'file1.pdf'

Processing: file2.pdf (pages 3-5)
  ✓ Successfully extracted 3 page(s)
  ✓ Added separator page for 'file2.pdf'

Processing: file3.pdf (pages 10-10)
  ✓ Successfully extracted 1 page(s)
  ✓ Added separator page for 'file3.pdf'

============================================================
✓ Merged PDF successfully saved: output/merged-20260111-143025.pdf
  Total files processed: 3
  Total pages merged: 8
============================================================
```

**Note**: The merged PDF will include separator pages after each section. Each separator page displays the filename in the center.

## Troubleshooting

**Error: Input folder 'pdf_input' not found!**
- Create the `pdf_input/` folder first

**Error: File not found**
- Make sure the filename in `PDF_CONFIG` matches the file in `pdf_input/`

**Error: Page X out of range**
- Check the total pages in the PDF and adjust the range in the configuration

## Customize

To change the default configuration, edit the constants at the top of the script:

```python
INPUT_FOLDER = "pdf_input"           # Input folder
OUTPUT_FOLDER = "output"             # Output folder
# Filename auto-generated: merged-{timestamp}.pdf
```

To change the filename format, edit this section in the `main()` function:

```python
# Change timestamp format or prefix as needed
timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
output_filename = f"merged-{timestamp}.pdf"
```

Examples:
- Change prefix: `f"combined-{timestamp}.pdf"`
- Change format: `strftime("%Y-%m-%d_%H%M%S")` → `merged-2026-01-11_143025.pdf`
- Without seconds: `strftime("%Y%m%d-%H%M")` → `merged-20260111-1430.pdf`

### Disable Separator Pages

If you don't want separator pages between sections, comment out these lines in the `merge_pdf_pages()` function:

```python
# Add separator page with filename
# separator_page = create_separator_page(filename)
# writer.add_page(separator_page)
```

### Customize Separator Pages

To customize the separator page appearance, edit the `create_separator_page()` function (extract_pdf_pages.py:69-109):
- Change font: `c.setFont("Helvetica-Bold", 24)` → use different font or size
- Change text position: Modify `x` and `y` coordinates
- Add more text or graphics: Use reportlab canvas methods

---

# Bahasa Indonesia

[English](#pdf-page-extractor--merger) | **Bahasa Indonesia**

Script Python untuk mengekstrak halaman tertentu dari multiple PDF files dan menggabungkannya menjadi satu file PDF.

## Instalasi

### Opsi 1: Menggunakan package manager sistem (Ubuntu/Debian) - **Direkomendasikan**

Ini adalah metode paling mudah dan aman untuk pengguna Ubuntu/Debian:

```bash
sudo apt update
sudo apt install python3-pypdf python3-reportlab
```

**Setelah instalasi selesai**, lanjutkan ke bagian [Cara Penggunaan](#cara-penggunaan) di bawah.

### Opsi 2: Menggunakan virtual environment (jika muncul error "externally-managed-environment")

Sistem Ubuntu/Debian modern memerlukan virtual environment untuk mencegah kerusakan package sistem:

```bash
# Buat virtual environment
python3 -m venv venv

# Aktifkan virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Jalankan script (saat venv aktif)
python3 extract_pdf_pages.py

# Nonaktifkan setelah selesai
deactivate
```

### Opsi 3: Menggunakan pip dengan --break-system-packages (TIDAK direkomendasikan)

Hanya gunakan jika Anda memahami risikonya:

```bash
python3 -m pip install -r requirements.txt --break-system-packages
```

### Opsi 4: Untuk distribusi Linux lainnya

```bash
# Fedora/RHEL
sudo dnf install python3-pip
pip install -r requirements.txt

# Arch Linux
sudo pacman -S python-pip python-pypdf python-reportlab
```

## Struktur Folder

```
nawextract-py/
├── extract_pdf_pages.py    # Script utama
├── requirements.txt         # Dependencies
├── pdf_input/              # Folder untuk PDF input (buat folder ini)
│   ├── file1.pdf
│   ├── file2.pdf
│   └── file3.pdf
└── output/                 # Folder untuk hasil (otomatis dibuat)
    └── merged-20260111-143025.pdf  # Format: merged-{timestamp}.pdf
```

## Mulai Cepat (Quick Start)

Setelah instalasi dependencies selesai, ikuti langkah berikut:

```bash
# 1. Masuk ke folder project
cd /home/nawcodes/Workspaces/nawextract-py

# 2. Buat folder untuk PDF input (jika belum ada)
mkdir -p pdf_input

# 3. Copy file PDF Anda ke folder pdf_input/
# Contoh: cp ~/Documents/bab3.pdf pdf_input/

# 4. Edit konfigurasi (buka dengan text editor)
nano extract_pdf_pages.py
# atau
code extract_pdf_pages.py

# 5. Jalankan script
python3 extract_pdf_pages.py

# 6. Cek hasil di folder output/
ls -lh output/
```

## Cara Penggunaan

### 1. Persiapan

Buat folder `pdf_input/` dan masukkan file-file PDF yang akan diproses:

```bash
mkdir -p pdf_input
# Copy file PDF ke folder pdf_input/
# Contoh: cp bab*.pdf pdf_input/
```

### 2. Konfigurasi

Edit bagian `PDF_CONFIG` di file `extract_pdf_pages.py`:

```python
PDF_CONFIG = [
    {"name": "file1.pdf", "pages": "15-18"},  # Ekstrak halaman 15-18
    {"name": "file2.pdf", "pages": "3-5"},    # Ekstrak halaman 3-5
    {"name": "file3.pdf", "pages": "10-10"},  # Ekstrak halaman 10 saja
]
```

**Format pages:**
- `"15-18"` = halaman 15 sampai 18
- `"10-10"` = halaman 10 saja
- `"1-100"` = halaman 1 sampai 100

**Contoh konfigurasi real (seperti di script Anda):**
```python
PDF_CONFIG = [
    {"name": "bab3.pdf", "pages": "14-17"},
    {"name": "bab4.pdf", "pages": "18-20"},
    {"name": "bab5.pdf", "pages": "23-28"},
    # ... dst
]
```

### 3. Jalankan Script

```bash
python3 extract_pdf_pages.py
```

### 4. Hasil

File hasil akan tersimpan di `output/` dengan format nama:
- `merged-YYYYMMDD-HHMMSS.pdf`
- Contoh: `merged-20260111-143025.pdf`

Setiap kali script dijalankan, akan membuat file baru dengan timestamp unik.

## Fitur

- Validasi file tidak ditemukan
- Validasi halaman di luar range
- Error handling yang baik
- Progress output yang jelas
- Mudah dikonfigurasi
- **Halaman pemisah otomatis**: Secara otomatis menyisipkan halaman kosong dengan nama file setelah setiap section PDF untuk identifikasi mudah

## Contoh Output

```
============================================================
PDF Page Extractor & Merger
============================================================

Processing: file1.pdf (pages 15-18)
  ✓ Successfully extracted 4 page(s)
  ✓ Added separator page for 'file1.pdf'

Processing: file2.pdf (pages 3-5)
  ✓ Successfully extracted 3 page(s)
  ✓ Added separator page for 'file2.pdf'

Processing: file3.pdf (pages 10-10)
  ✓ Successfully extracted 1 page(s)
  ✓ Added separator page for 'file3.pdf'

============================================================
✓ Merged PDF successfully saved: output/merged-20260111-143025.pdf
  Total files processed: 3
  Total pages merged: 8
============================================================
```

**Catatan**: PDF gabungan akan menyertakan halaman pemisah setelah setiap section. Setiap halaman pemisah menampilkan nama file di tengah.

## Troubleshooting

**Error: Folder input 'pdf_input' tidak ditemukan**
- Buat folder `pdf_input/` terlebih dahulu

**Error: File tidak ditemukan**
- Pastikan nama file di `PDF_CONFIG` sesuai dengan file di folder `pdf_input/`

**Error: Halaman X di luar range**
- Periksa total halaman di PDF dan sesuaikan range di konfigurasi

## Customize

Untuk mengubah konfigurasi default, edit konstanta di bagian atas script:

```python
INPUT_FOLDER = "pdf_input"           # Folder input
OUTPUT_FOLDER = "output"             # Folder output
# Nama file otomatis: merged-{timestamp}.pdf
```

Jika ingin mengubah format nama file, edit bagian ini di function `main()`:

```python
# Ubah format timestamp atau prefix sesuai kebutuhan
timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
output_filename = f"merged-{timestamp}.pdf"
```

Contoh customisasi:
- Ganti prefix: `f"gabungan-{timestamp}.pdf"`
- Ganti format: `strftime("%Y-%m-%d_%H%M%S")` → `merged-2026-01-11_143025.pdf`
- Tanpa detik: `strftime("%Y%m%d-%H%M")` → `merged-20260111-1430.pdf`

### Menonaktifkan Halaman Pemisah

Jika Anda tidak ingin halaman pemisah antar section, comment out baris ini di fungsi `merge_pdf_pages()`:

```python
# Add separator page with filename
# separator_page = create_separator_page(filename)
# writer.add_page(separator_page)
```

### Kustomisasi Halaman Pemisah

Untuk mengubah tampilan halaman pemisah, edit fungsi `create_separator_page()` (extract_pdf_pages.py:69-109):
- Ubah font: `c.setFont("Helvetica-Bold", 24)` → gunakan font atau ukuran berbeda
- Ubah posisi teks: Modifikasi koordinat `x` dan `y`
- Tambah teks atau grafik lain: Gunakan metode reportlab canvas
