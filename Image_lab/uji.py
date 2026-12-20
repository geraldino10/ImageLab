"""Jalankan dengan python uji.py untuk memeriksa hitungan piksel."""
import unittest
from PIL import Image
from imagelib import grayscale, negative, brightness, aesthetic_filter, polaroid


class UjiImageLab(unittest.TestCase):
    def test_fitur_warna(self):
        foto = Image.new("RGB", (1, 1), (100, 150, 200))
        self.assertEqual(grayscale(foto).getpixel((0, 0)), (140, 140, 140))
        self.assertEqual(negative(foto).getpixel((0, 0)), (155, 105, 55))
        self.assertEqual(brightness(foto, 80).getpixel((0, 0)), (180, 230, 255))
        self.assertEqual(aesthetic_filter(foto, 1).getpixel((0, 0)), (120, 160, 190))
        self.assertEqual(aesthetic_filter(foto, 2).getpixel((0, 0)), (90, 150, 220))
        self.assertEqual(aesthetic_filter(foto, 3).getpixel((0, 0)), (192, 171, 133))
        self.assertEqual(foto.getpixel((0, 0)), (100, 150, 200))

    def test_bingkai_dan_posisi(self):
        for lebar, tinggi, tebal in [(1, 1, 1), (99, 59, 2), (60, 110, 3), (40, 40, 2)]:
            foto = Image.new("RGB", (lebar, tinggi))
            for y in range(tinggi):
                for x in range(lebar):
                    foto.putpixel((x, y), (x, y, 150))
            awal = foto.tobytes()
            hasil = polaroid(foto)
            self.assertEqual(hasil.size, (lebar + 2*tebal, tinggi + 4*tebal))
            for y in range(hasil.height):
                for x in range(hasil.width):
                    if tebal <= x < lebar + tebal and tebal <= y < tinggi + tebal:
                        harapan = (x - tebal, y - tebal, 150)
                    else:
                        harapan = (255, 255, 255)
                    self.assertEqual(hasil.getpixel((x, y)), harapan)
            self.assertEqual(foto.tobytes(), awal)

    def test_ukuran_normal(self):
        foto = Image.new("RGB", (800, 600))
        hasil = polaroid(foto)
        self.assertEqual(hasil.size, (860, 720))
        self.assertEqual(hasil.getpixel((30, 629)), (0, 0, 0))
        self.assertEqual(hasil.getpixel((30, 630)), (255, 255, 255))


if __name__ == "__main__":
    unittest.main()
