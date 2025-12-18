# LABOTARIUM PYTHON 9

## Praktikum Python String 

### Deskripsi

Program ini merupakan aplikasi Python sederhana yang berfokus pada **pengolahan dan validasi string** dengan menggunakan string awal **"Hello World"** sebagai objek utama pemrosesan. Program menjalankan beberapa operasi string dasar seperti indexing, slicing, manipulasi teks, dan formatting, kemudian menerapkannya dalam sebuah **simulasi validasi form input** (nama, nomor telepon, dan email).

Saat program dijalankan, sistem akan:

1. Menampilkan hasil berbagai operasi string berdasarkan teks awal.
2. Menampilkan contoh penggunaan format string dengan variabel.
3. Meminta input dari pengguna dan memvalidasi data tersebut menggunakan method string bawaan Python.

Program ini dibuat agar pengguna dapat melihat **alur eksekusi program secara langsung**, mulai dari pemrosesan string hingga penerapan pada kasus nyata.

---

### Tujuan

1. Memahami operasi dasar string di Python.
2. Menerapkan manipulasi string sesuai latihan.
3. Mengimplementasikan operasi string pada studi kasus validasi form input.

---

### Fitur Program

#### 1. Latihan (1)

* Menghitung jumlah karakter string (`len()`)
* Mengambil karakter terakhir (index negatif)
* Mengambil substring dengan slicing
* Menghapus spasi pada string (`replace()`)
* Mengubah string menjadi huruf besar (`upper()`)
* Mengubah string menjadi huruf kecil (`lower()`)
* Mengganti karakter tertentu (`replace()`)

#### 2. Latihan (2)

* Menggabungkan string dengan variabel menggunakan `format()`

#### 3. Studi Kasus – Validasi Form Input

* Validasi **nama** (hanya huruf)
* Validasi **nomor telepon** (hanya angka)
* Validasi **email** (harus mengandung `@` dan `.`)
* Menampilkan hasil validasi

---

### Teknologi yang Digunakan

* Bahasa Pemrograman: **Python 3**
* Library tambahan: **Tidak ada** (menggunakan built-in string method)

---

### Cara Menjalankan Program

1. Program dibuat dalam satu file Python (misalnya: `string_praktikum.py`).
2. Saat program dijalankan, Python akan mengeksekusi kode secara berurutan dari atas ke bawah.
3. Pada tahap awal, program langsung menampilkan hasil operasi string (tanpa input pengguna).
4. Setelah itu, program masuk ke bagian validasi form dan meminta pengguna memasukkan:

   * Nama lengkap
   * Nomor telepon
   * Email
5. Program akan memproses input tersebut dan menampilkan hasil validasi.

Untuk menjalankan program, gunakan perintah:

```bash
python string_praktikum.py
```
---

### Kesimpulan

Program ini menggabungkan seluruh latihan dan studi kasus dalam satu file Python sehingga memudahkan pemahaman konsep string dan penerapannya dalam kasus nyata.
