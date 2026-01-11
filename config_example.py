"""
Contoh-contoh konfigurasi PDF_CONFIG untuk berbagai use case
Copy salah satu contoh ke extract_pdf_pages.py sesuai kebutuhan
"""

# ===== CONTOH 1: Ekstrak beberapa halaman dari beberapa file =====
PDF_CONFIG_EXAMPLE_1 = [
    {"name": "buku_matematika.pdf", "pages": "15-18"},
    {"name": "buku_fisika.pdf", "pages": "3-5"},
    {"name": "buku_kimia.pdf", "pages": "10-10"},
]

# ===== CONTOH 2: Ekstrak banyak range dari satu file =====
# Untuk ini, ulangi nama file dengan range berbeda
PDF_CONFIG_EXAMPLE_2 = [
    {"name": "textbook.pdf", "pages": "1-5"},
    {"name": "textbook.pdf", "pages": "15-20"},
    {"name": "textbook.pdf", "pages": "45-50"},
]

# ===== CONTOH 3: Ekstrak halaman tunggal dari banyak file =====
PDF_CONFIG_EXAMPLE_3 = [
    {"name": "doc1.pdf", "pages": "1-1"},
    {"name": "doc2.pdf", "pages": "1-1"},
    {"name": "doc3.pdf", "pages": "1-1"},
    {"name": "doc4.pdf", "pages": "1-1"},
]

# ===== CONTOH 4: Mix antara single page dan range =====
PDF_CONFIG_EXAMPLE_4 = [
    {"name": "introduction.pdf", "pages": "1-10"},
    {"name": "chapter1.pdf", "pages": "5-5"},
    {"name": "chapter2.pdf", "pages": "12-25"},
    {"name": "conclusion.pdf", "pages": "99-100"},
]

# ===== CONTOH 5: Ekstrak seluruh dokumen (contoh 100 halaman) =====
PDF_CONFIG_EXAMPLE_5 = [
    {"name": "complete_document.pdf", "pages": "1-100"},
]


# ===== TIPS =====
"""
1. Nomor halaman menggunakan 1-based index (halaman pertama = 1)
2. Format range: "start-end" (contoh: "10-20")
3. Untuk satu halaman saja: "X-X" (contoh: "15-15")
4. Urutan dalam list = urutan halaman di output PDF
5. Bisa duplicate file yang sama dengan range berbeda
6. Pastikan nama file sesuai dengan file di folder pdf_input/
"""
