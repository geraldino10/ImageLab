# ImageLab

Aplikasi terminal untuk mengolah foto JPG atau PNG. Kelima fitur bekerja pada baris angka RGB dengan fungsi yang ditulis di `imagelib/processing.py`. Hanya `imagelib/image_io.py` yang memakai Pillow.

## Menjalankan di VS Code

Ekstrak ZIP dan buka folder yang langsung berisi `main.py`, `foto.jpg` dan `requirements.txt`. Buka Terminal → New Terminal. Jalankan perintah berikut dari folder itu.

```powershell
python -m pip install -r requirements.txt
python main.py
```

Jika PowerShell belum mengenali perintah python dan kamu memakai Python 3.13 di lokasi instalasi standar pengguna Windows, gunakan perintah berikut.

```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" -m pip install -r requirements.txt
& "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" main.py
```

Untuk memperbarui folder proyek lama, salin `main.py`, `uji.py` dan ketiga berkas .py dalam `imagelib` sebagai satu kesatuan. Fungsi kini menerima daftar baris RGB. Simpan folder output lama dan jangan salin folder __pycache__. Kamu juga bisa langsung menjalankan folder baru secara terpisah.

## Demo cepat

1. Pilih 3, masukkan foto.jpg, lalu ketik 40. Tekan Enter untuk nama otomatis. Buka output/foto_brightness.png.
2. Pilih 4, masukkan foto.jpg, pilih 3 untuk Vintage dan ketik kenangan sebagai nama hasil.
3. Pilih 5, masukkan output/kenangan_aesthetic.png dan ketik kenangan lagi. Buka output/kenangan_polaroid.png. Jika nama sudah dipakai, ikuti nama terbaru yang tertera di terminal.
4. Pilih 0 untuk keluar.

Foto contoh berupa ilustrasi 600 × 560 piksel. Hasil Polaroid menjadi 656 × 672 piksel. Untuk foto beresolusi tinggi, program perlu waktu tambahan karena mengunjungi setiap piksel.

## Apa yang direvisi?

| Tugas | Kode sebelumnya | Implementasi sekarang |
|---|---|---|
| Membaca ukuran saat memproses | gambar.width, gambar.height | ukuran(gambar) menghitung panjang baris dan jumlah baris |
| Membuat tempat hasil | gambar.copy() atau Image.new() | buat_gambar() menyiapkan baris baru, termasuk bingkai putih |
| Membaca warna | getpixel() | baca_piksel() mengakses tiga angka pada baris y |
| Menulis warna | putpixel() | tulis_piksel() mengisi tiga angka pada baris hasil |
| Membuka dan menyimpan foto | Pillow | Pillow hanya di image_io.py |

Di `main.py`, `path` berisi lokasi berkas. Fungsi `load_image(path)` membuka foto, mengubahnya ke RGB dan mengambil data byte. Variabel `gambar` menyimpan daftar baris. Setiap baris adalah `bytearray`, tipe bawaan Python yang menyimpan angka dari 0 sampai 255. Seperti versi sebelumnya, konversi ke RGB menghilangkan transparansi PNG.

Di `processing.py`, fungsi efek menentukan warna dan posisi piksel. Variabel `hasil` menyimpan daftar baris baru. Di `image_io.py`, fungsi `save_image()` menggabungkan baris hasil dan memakai Pillow untuk menulis PNG. Modul os di main.py mengurus folder dan nama berkas.

## Cara menjelaskan perhitungan

Baris `[100, 150, 200, 20, 30, 40]` berisi dua piksel. Indeks awal tiap piksel adalah `i = 3 * x` karena warna RGB membutuhkan tiga angka. Untuk piksel kedua, x = 1 sehingga i = 3. Nilai di indeks 3, 4, dan 5 adalah (20, 30, 40). Pada Brightness +40, warna itu berubah menjadi (60, 70, 80).

| Fungsi | Cara kerja | Contoh dari RGB (100, 150, 200) |
|---|---|---|
| Grayscale | Hitung int(0,299R + 0,587G + 0,114B) dan isi ketiga kanal dengan nilai yang sama | (140, 140, 140) |
| Negative | Kurangi 255 dengan masing-masing nilai kanal | (155, 105, 55) |
| Brightness +40 | Tambahkan 40 ke setiap kanal lalu batasi ke 0–255 | (140, 190, 240) |
| Aesthetic Filter | Warm menambah (20, 10, −10), Cool menambah (−10, 0, 20), Vintage menerapkan bobot sepia | Warm (120, 160, 190), Cool (90, 150, 220), Vintage (192, 171, 133) |
| Polaroid | Geser piksel ke (x + t, y + t) di atas bidang putih. t adalah 5% dari sisi terpendek, dibulatkan ke bawah, minimal 1 piksel | Warna tetap (100, 150, 200) |

Grayscale dan Sepia menggunakan rumus yang dikenal dalam pengolahan citra. Implementasi akses piksel, perulangan, perhitungan dan penempatan ditulis di dalam imagelib. Operator serta fungsi bawaan Python seperti int(), max() dan min() tetap digunakan.

## Bukti untuk demonstrasi di depan dosen

Jalankan tes ini dari folder proyek.

```powershell
python -S uji.py
```

Jika menggunakan lokasi Python secara langsung, jalankan perintah berikut.

```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" -S uji.py
```

Tes ini menggunakan data piksel buatan sehingga tidak perlu membaca foto. Opsi -S menonaktifkan pemuatan otomatis modul site. Setelah semua tes lulus, skrip juga memeriksa apakah PIL pernah dimuat dan masih ada di daftar modul. Tiga kelompok tes memeriksa warna, posisi piksel dan ukuran bingkai. Saat menjalankan aplikasi utama, gunakan perintah biasa agar Pillow tersedia untuk berkas foto.

Pada presentasi, sesuaikan contoh kode slide 8 dengan isi fungsi grayscale() di processing.py. Untuk slide 7, jelaskan bahwa hanya image_io.py yang memuat Pillow ketika membuka atau menyimpan gambar.
