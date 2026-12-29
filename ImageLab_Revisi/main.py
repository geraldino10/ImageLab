import os
from imagelib import load_image, save_image
from imagelib import grayscale, negative, brightness
from imagelib import aesthetic_filter, polaroid, ukuran


def tampilkan_menu():
    print('\n===== IMAGELAB =====')
    print('1. Grayscale')
    print('2. Negative')
    print('3. Brightness')
    print('4. Aesthetic Filter')
    print('5. Polaroid Effect')
    print('0. Keluar')
    print('====================')


def main():
    os.makedirs('output', exist_ok=True)
    while True:
        tampilkan_menu()
        pilihan = input('Pilih menu: ').strip()
        if pilihan == '0':
            print('Program selesai.')
            break
        if pilihan not in ['1', '2', '3', '4', '5']:
            print('Pilihan tidak valid!')
            continue
        path = input('Masukkan path gambar: ').strip().strip('"')
        try:
            gambar = load_image(path)
            if pilihan == '1':
                hasil = grayscale(gambar)
                nama = 'grayscale'
            elif pilihan == '2':
                hasil = negative(gambar)
                nama = 'negative'
            elif pilihan == '3':
                nilai = int(input('Brightness (-255 sampai 255): '))
                if nilai < -255 or nilai > 255:
                    print('Nilai tidak valid!')
                    continue
                hasil = brightness(gambar, nilai)
                nama = 'brightness'
            elif pilihan == '4':
                print('1. Warm\n2. Cool\n3. Vintage')
                jenis = int(input('Pilih filter: '))
                if jenis < 1 or jenis > 3:
                    print('Filter tidak valid!')
                    continue
                hasil = aesthetic_filter(gambar, jenis)
                nama = 'aesthetic'
            elif pilihan == '5':
                hasil = polaroid(gambar)
                lebar, tinggi = ukuran(hasil)
                print(f"Ukuran hasil {lebar} x {tinggi} piksel.")
                nama = 'polaroid'

            nama_file = input('Nama hasil tanpa ekstensi (Enter untuk otomatis): ').strip()
            if not nama_file:
                nama_file = os.path.splitext(os.path.basename(path))[0]
            if any(tanda in nama_file for tanda in '<>:"/\\|?*'):
                print('Gunakan nama file saja, tanpa lokasi folder.')
                continue
            dasar = os.path.join('output', nama_file + '_' + nama)
            lokasi = dasar + '.png'
            nomor = 2
            while os.path.exists(lokasi):
                lokasi = dasar + '_' + str(nomor) + '.png'
                nomor += 1
            save_image(hasil, lokasi)
            print('Disimpan di:', os.path.abspath(lokasi))
        except ModuleNotFoundError as pesan:
            if pesan.name != 'PIL':
                raise
            print('Instal Pillow dengan python -m pip install -r requirements.txt')
            break
        except ValueError:
            print('Input tidak valid!')
        except OSError as pesan:
            print('Gagal membuka atau menyimpan gambar.', pesan)


if __name__ == '__main__':
    main()
