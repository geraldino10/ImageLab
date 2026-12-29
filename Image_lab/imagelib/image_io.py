from PIL import Image


def load_image(path):
    with Image.open(path) as gambar:
        return gambar.convert('RGB')


def save_image(gambar, path):
    gambar.save(path)
