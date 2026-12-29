"""Jalankan python -S uji.py untuk menguji algoritma tanpa membuka file foto."""
import sys
import unittest
from imagelib import grayscale, negative, brightness, aesthetic_filter, polaroid
from imagelib import ukuran, buat_gambar, baca_piksel, tulis_piksel


class UjiImageLab(unittest.TestCase):
    def test_fitur_warna(self):
        # Satu baris, satu piksel RGB.
        foto = [bytearray([100, 150, 200])]
        self.assertEqual(grayscale(foto), [bytearray([140, 140, 140])])
        self.assertEqual(negative(foto), [bytearray([155, 105, 55])])
        self.assertEqual(brightness(foto, 40), [bytearray([140, 190, 240])])
        self.assertEqual(brightness(foto, 80), [bytearray([180, 230, 255])])
        self.assertEqual(brightness(foto, -150), [bytearray([0, 0, 50])])
        self.assertEqual(aesthetic_filter(foto, 1), [bytearray([120, 160, 190])])
        self.assertEqual(aesthetic_filter(foto, 2), [bytearray([90, 150, 220])])
        self.assertEqual(aesthetic_filter(foto, 3), [bytearray([192, 171, 133])])
        self.assertEqual(foto, [bytearray([100, 150, 200])])

    def test_bingkai_dan_posisi(self):
        for lebar, tinggi, tebal in [(1, 1, 1), (99, 59, 2), (60, 110, 3), (40, 40, 2)]:
            foto = buat_gambar(lebar, tinggi, (0, 0, 0))
            for y in range(tinggi):
                for x in range(lebar):
                    tulis_piksel(foto, x, y, x, y, 150)
            awal = b"".join(foto)
            hasil = polaroid(foto)
            w, h = ukuran(hasil)
            self.assertEqual((w, h), (lebar + 2*tebal, tinggi + 4*tebal))
            for y in range(h):
                for x in range(w):
                    if tebal <= x < lebar + tebal and tebal <= y < tinggi + tebal:
                        harapan = (x - tebal, y - tebal, 150)
                    else:
                        harapan = (255, 255, 255)
                    self.assertEqual(baca_piksel(hasil, x, y), harapan)
            self.assertEqual(b"".join(foto), awal)

    def test_ukuran_normal(self):
        foto = buat_gambar(800, 600, (0, 0, 0))
        hasil = polaroid(foto)
        self.assertEqual(ukuran(hasil), (860, 720))
        self.assertEqual(baca_piksel(hasil, 30, 629), (0, 0, 0))
        self.assertEqual(baca_piksel(hasil, 30, 630), (255, 255, 255))


if __name__ == "__main__":
    tes = unittest.main(exit=False, verbosity=2)
    if not tes.result.wasSuccessful():
        sys.exit(1)
    if "PIL" in sys.modules:
        sys.exit("Pillow termuat saat pengujian. Cek kembali bagian import.")
    print("Lima fitur berhasil diuji tanpa memuat Pillow.")
