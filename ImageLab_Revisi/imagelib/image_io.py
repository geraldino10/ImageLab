"""Pillow hanya dimuat ketika berkas gambar dibuka atau disimpan."""


def load_image(path):
    from PIL import Image

    with Image.open(path) as foto:
        lebar, tinggi = foto.size
        data = foto.convert("RGB").tobytes()

    # Setiap baris berisi 3 angka per piksel (merah, hijau, biru).
    panjang = lebar * 3
    gambar = []
    for y in range(tinggi):
        awal = y * panjang
        baris = bytearray(data[awal:awal + panjang])
        gambar.append(baris)
    return gambar


def save_image(gambar, path):
    from PIL import Image

    tinggi = len(gambar)
    lebar = len(gambar[0]) // 3
    data = b"".join(gambar)
    foto = Image.frombytes("RGB", (lebar, tinggi), data)
    foto.save(path, format="PNG")
