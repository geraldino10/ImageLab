from PIL import Image


def grayscale(gambar):
    hasil = gambar.copy()
    for y in range(gambar.height):
        for x in range(gambar.width):
            r, g, b = gambar.getpixel((x, y))
            abu = int(0.299*r + 0.587*g + 0.114*b)
            hasil.putpixel((x, y), (abu, abu, abu))
    return hasil


def negative(gambar):
    hasil = gambar.copy()
    for y in range(gambar.height):
        for x in range(gambar.width):
            r, g, b = gambar.getpixel((x, y))
            r_baru = 255 - r
            g_baru = 255 - g
            b_baru = 255 - b
            hasil.putpixel((x, y), (r_baru, g_baru, b_baru))
    return hasil


def brightness(gambar, nilai):
    hasil = gambar.copy()
    for y in range(gambar.height):
        for x in range(gambar.width):
            r, g, b = gambar.getpixel((x, y))
            r_baru = max(0, min(255, r + nilai))
            g_baru = max(0, min(255, g + nilai))
            b_baru = max(0, min(255, b + nilai))
            hasil.putpixel((x, y), (r_baru, g_baru, b_baru))
    return hasil


def aesthetic_filter(gambar, jenis):
    hasil = gambar.copy()
    for y in range(gambar.height):
        for x in range(gambar.width):
            r, g, b = gambar.getpixel((x, y))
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
            hasil.putpixel((x, y), (r_baru, g_baru, b_baru))
    return hasil


def polaroid(gambar):
    """Bingkai otomatis 5% dari sisi terpendek, minimal 1 piksel."""
    lebar, tinggi = gambar.size
    tebal = max(1, min(lebar, tinggi) // 20)
    bawah = 3 * tebal
    lebar_baru = lebar + 2 * tebal
    tinggi_baru = tinggi + tebal + bawah

    # Pillow menyediakan kanvas kosong. Kita tentukan posisi tiap piksel.
    putih = (255, 255, 255)
    hasil = Image.new("RGB", (lebar_baru, tinggi_baru), putih)
    for y in range(tinggi):
        for x in range(lebar):
            warna = gambar.getpixel((x, y))
            x_baru = x + tebal
            y_baru = y + tebal
            hasil.putpixel((x_baru, y_baru), warna)
    return hasil
