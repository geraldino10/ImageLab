# ImageLab • Polaroid Effect

## Menjalankan di VS Code

1. Ekstrak ZIP. Buka folder yang langsung berisi main.py dan requirements.txt.
2. Buka **Terminal → New Terminal**.
3. Untuk Python 3.13 di Windows, jalankan dua perintah PowerShell berikut.

~~~powershell
& "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" -m pip install -r requirements.txt
& "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" main.py
~~~

Jika perintah python sudah dikenali, cukup jalankan perintah berikut. Instalasi Pillow hanya perlu dilakukan sekali.

~~~powershell
python -m pip install -r requirements.txt
python main.py
~~~

## Demo singkat

1. Letakkan foto.jpg di sebelah main.py atau gunakan lokasi lengkap foto di laptop.
2. Pilih menu 5 dan masukkan foto.jpg. Program langsung menambahkan bingkai otomatis.
3. Tekan Enter untuk nama otomatis. Buka output/foto_polaroid.png. Jika nama itu sudah dipakai, program menambahkan nomor.
4. Pilih 0 untuk keluar. Untuk membuat versi bergaya retro, coba menu 4 → Vintage dahulu. Masukkan lokasi hasil Vintage saat menjalankan menu 5.

Program mempertahankan seluruh foto tanpa memotongnya. Efek ini menambahkan bingkai putih pada foto. Warna isi foto RGB tetap sama. Latar merah pada ilustrasi presentasi tidak disertakan.

Gambar dibaca dalam mode RGB. Transparansi PNG tidak dipertahankan. Hasil disimpan di folder output dalam direktori tempat perintah dijalankan. Nama yang sama diberi nomor agar hasil lama tetap ada. Foto beresolusi tinggi perlu waktu lebih lama.

## Bagian kode untuk presentasi

- main.py menerima pilihan, lokasi foto, dan parameter lalu memanggil fungsi dan menyimpan hasil.
- imagelib/__init__.py menyediakan fungsi agar dapat diimpor dari paket imagelib.
- imagelib/image_io.py menggunakan Pillow untuk membuka foto, mengonversi ke RGB, dan menyimpan gambar.
- imagelib/processing.py memuat rumus kelima fitur. Kode memakai objek Pillow untuk menyalin dan mengakses piksel. Perhitungan warna, ukuran kanvas, dan perpindahan koordinat ditulis langsung dalam Python.
- uji.py memeriksa nilai piksel tanpa memerlukan foto tambahan. Jalankan python uji.py dari folder proyek.

| Menu | Fungsi | Cara kerja |
|---|---|---|
| 1 | Grayscale | Hitung int(0,299R + 0,587G + 0,114B). Salin ke tiga kanal. Fungsi int membuang pecahan. |
| 2 | Negative | Ganti tiap nilai C dengan 255 − C. |
| 3 | Brightness | Tambahkan nilai pengguna pada tiap kanal lalu batasi ke 0–255. |
| 4 | Aesthetic Filter | Warm menambah (20, 10, −10), Cool menambah (−10, 0, 20), Vintage memakai campuran sepia berbobot. |
| 5 | Polaroid Effect | Hitung ukuran kanvas putih dan salin piksel foto ke posisi baru. |

## Algoritma Polaroid untuk presentasi

Di imagelib/processing.py, fungsi polaroid(gambar) menghitung ketebalan bingkai t secara otomatis. Nilainya 5% dari sisi terpendek foto, dibulatkan ke bawah dengan batas minimal 1 piksel. Rumus Python yang digunakan adalah `tebal = max(1, min(lebar, tinggi) // 20)`.

- Kiri, kanan, dan atas masing-masing t. Bingkai bawah 3t. Perbandingan ini merupakan pilihan desain.
- Lebar baru = lebar + 2t. Tinggi baru = tinggi + 4t.
- Image.new dari Pillow membuat kanvas putih RGB (255, 255, 255).
- Perulangan y membaca setiap baris. Perulangan x membaca setiap kolom. getpixel mengambil warna piksel asli, lalu putpixel menulisnya ke (x + t, y + t). Titik (0, 0) berada di kiri atas. Area yang tidak diisi tetap putih.

Contoh untuk foto 800 × 600 piksel dan ketebalan otomatis 600 // 20 = 30 piksel. Bingkai bawah 90 piksel. Lebar hasil 800 + 60 = 860 dan tinggi hasil 600 + 30 + 90 = 720. Piksel (100, 50) berpindah ke (130, 80) dan mempertahankan nilai RGB aslinya.
