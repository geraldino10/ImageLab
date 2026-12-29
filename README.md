# ImageLab

**Tugas Besar Sistem Multimedia · Telkom University Jakarta**

ImageLab adalah aplikasi terminal untuk mengedit foto JPG dan PNG. Kamu bisa mengubah warna, mengatur kecerahan, atau menambahkan bingkai putih seperti foto instan. Setiap hasil edit tersimpan sebagai berkas PNG baru di folder `output/`, sehingga foto asli tetap utuh.

## Fitur

| Menu | Fitur | Hasil dan pilihan |
| :---: | --- | --- |
| 1 | **Grayscale** | Mengubah foto menjadi hitam putih dengan gradasi abu-abu. |
| 2 | **Negative** | Membalik warna seperti negatif film. Merah berubah menjadi biru kehijauan. |
| 3 | **Brightness** | Mengatur kecerahan dari `-255` sampai `255`. Coba `-40` untuk mempergelap atau `40` untuk mencerahkan. |
| 4 | **Aesthetic Filter** | Pilih `1` untuk Warm, `2` untuk Cool, atau `3` untuk Vintage. |
| 5 | **Polaroid Effect** | Menambahkan bingkai putih otomatis dengan sisi bawah lebih lebar tanpa memotong foto. |

## Menjalankan ImageLab

Siapkan Python 3. Proyek ini menggunakan Pillow untuk membaca dan menyimpan gambar serta mengakses piksel. Paket lokal [imagelib](imagelib/processing.py) memuat perhitungan kelima efek.

1. Buka folder yang berisi [main.py](main.py) dan [requirements.txt](requirements.txt) di VS Code.
2. Pilih **Terminal → New Terminal**.
3. Jalankan perintah berikut satu per satu. Perintah pertama cukup dijalankan sekali untuk memasang dependensi.

```powershell
python -m pip install -r requirements.txt
python main.py
```

<details>
<summary>Jika Windows tidak mengenali perintah <code>python</code></summary>

Jika Python 3.13 sudah terpasang di folder pengguna Windows, jalankan tiga baris ini di terminal PowerShell yang sama.

```powershell
$py = "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe"
& $py -m pip install -r requirements.txt
& $py main.py
```

</details>

## Mencoba efek pertama

Letakkan foto bernama `foto.jpg` di folder yang sama dengan `main.py`. Pilih menu `1`, masukkan nama foto, lalu tekan **Enter** tanpa mengetik nama hasil.

```text
Pilih menu: 1
Masukkan path gambar: foto.jpg
Nama hasil tanpa ekstensi (Enter untuk otomatis):
```

Buka `output/foto_grayscale.png` untuk melihat hasilnya. Jika nama tersebut sudah ada, ImageLab menambahkan nomor, misalnya `foto_grayscale_2.png`. Ketik `0` di menu utama untuk keluar.

## Menggabungkan Vintage dan Polaroid

Untuk membuat foto sepia berbingkai putih, gunakan hasil edit pertama sebagai masukan kedua.

| Langkah | Menu | Lokasi gambar | Pilihan tambahan | Nama hasil yang diketik |
| --- | :---: | --- | --- | --- |
| Beri nuansa Vintage | `4` | `foto.jpg` | `3` (Vintage) | `kenangan` |
| Tambahkan bingkai | `5` | `output/kenangan_aesthetic.png` | Tidak ada | `kenangan` |

Hasil akhir ada di `output/kenangan_polaroid.png`. Jika aplikasi menambahkan nomor pada hasil pertama, gunakan nama lengkap yang muncul di terminal saat menjalankan langkah kedua.

## Berkas utama

| Berkas | Fungsi |
| --- | --- |
| [main.py](main.py) | Menampilkan menu, menerima pilihan, dan menentukan nama berkas hasil. |
| [imagelib/processing.py](imagelib/processing.py) | Menghitung perubahan warna dan posisi piksel untuk kelima efek. |
| [imagelib/image_io.py](imagelib/image_io.py) | Membuka gambar, mengubahnya ke mode RGB, dan menyimpan hasil. |
| [`imagelib/__init__.py`](imagelib/__init__.py) | Menyediakan fungsi yang digunakan oleh program utama. |
| [requirements.txt](requirements.txt) | Mencantumkan kebutuhan Pillow versi 10.1.0 atau lebih baru. |
| [uji.py](uji.py) | Memeriksa perubahan warna, posisi piksel, dan ukuran bingkai. |

## Pengujian

Jalankan perintah ini dari folder proyek.

```powershell
python uji.py
```

Jika ketiga pengujian berhasil, terminal menampilkan `OK`.

> ImageLab memproses gambar dalam mode RGB sehingga hasil edit PNG tidak mempertahankan transparansi gambar asli.
