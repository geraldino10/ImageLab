"""Lima efek ImageLab. Satu baris gambar berisi R, G, B, R, G, B, ..."""


def ukuran(gambar):
    lebar = len(gambar[0]) // 3
    tinggi = len(gambar)
    return lebar, tinggi


def buat_gambar(lebar, tinggi, warna):
    # Setiap baris punya tempat penyimpanan sendiri.
    gambar = []
    for y in range(tinggi):
        baris = bytearray(warna) * lebar
        gambar.append(baris)
    return gambar


def baca_piksel(gambar, x, y):
    # Setiap piksel menempati tiga indeks berturut-turut, yaitu R, G, B.
    i = 3 * x
    baris = gambar[y]
    return baris[i], baris[i + 1], baris[i + 2]


def tulis_piksel(gambar, x, y, r, g, b):
    i = 3 * x
    baris = gambar[y]
    baris[i] = r
    baris[i + 1] = g
    baris[i + 2] = b


def grayscale(gambar):
    lebar, tinggi = ukuran(gambar)
    hasil = buat_gambar(lebar, tinggi, (0, 0, 0))
    for y in range(tinggi):
        for x in range(lebar):
            r, g, b = baca_piksel(gambar, x, y)
            abu = int(0.299*r + 0.587*g + 0.114*b)
            tulis_piksel(hasil, x, y, abu, abu, abu)
    return hasil


def negative(gambar):
    lebar, tinggi = ukuran(gambar)
    hasil = buat_gambar(lebar, tinggi, (0, 0, 0))
    for y in range(tinggi):
        for x in range(lebar):
            r, g, b = baca_piksel(gambar, x, y)
            r_baru = 255 - r
            g_baru = 255 - g
            b_baru = 255 - b
            tulis_piksel(hasil, x, y, r_baru, g_baru, b_baru)
    return hasil


def brightness(gambar, nilai):
    lebar, tinggi = ukuran(gambar)
    hasil = buat_gambar(lebar, tinggi, (0, 0, 0))
    for y in range(tinggi):
        for x in range(lebar):
            r, g, b = baca_piksel(gambar, x, y)
            r_baru = max(0, min(255, r + nilai))
            g_baru = max(0, min(255, g + nilai))
            b_baru = max(0, min(255, b + nilai))
            tulis_piksel(hasil, x, y, r_baru, g_baru, b_baru)
    return hasil


def aesthetic_filter(gambar, jenis):
    lebar, tinggi = ukuran(gambar)
    hasil = buat_gambar(lebar, tinggi, (0, 0, 0))
    for y in range(tinggi):
        for x in range(lebar):
            r, g, b = baca_piksel(gambar, x, y)
            if jenis == 1:  # Warm
                r_baru = min(255, r + 20)
                g_baru = min(255, g + 10)
                b_baru = max(0, b - 10)
            elif jenis == 2:  # Cool
                r_baru = max(0, r - 10)
                g_baru = g
                b_baru = min(255, b + 20)
            else:  # Vintage
                r_baru = min(255, int(0.393*r + 0.769*g + 0.189*b))
                g_baru = min(255, int(0.349*r + 0.686*g + 0.168*b))
                b_baru = min(255, int(0.272*r + 0.534*g + 0.131*b))
            tulis_piksel(hasil, x, y, r_baru, g_baru, b_baru)
    return hasil


def polaroid(gambar):
    """Bingkai otomatis 5% dari sisi terpendek, minimal 1 piksel."""
    lebar, tinggi = ukuran(gambar)
    tebal = max(1, min(lebar, tinggi) // 20)
    bawah = 3 * tebal
    lebar_baru = lebar + 2 * tebal
    tinggi_baru = tinggi + tebal + bawah

    putih = (255, 255, 255)
    hasil = buat_gambar(lebar_baru, tinggi_baru, putih)
    for y in range(tinggi):
        for x in range(lebar):
            r, g, b = baca_piksel(gambar, x, y)
            x_baru = x + tebal
            y_baru = y + tebal
            tulis_piksel(hasil, x_baru, y_baru, r, g, b)
    return hasil
