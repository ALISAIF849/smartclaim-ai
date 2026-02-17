import imagehash
from PIL import Image

def generate_hash(path):
    return str(imagehash.phash(Image.open(path)))

def fraud_score(hash_value):
    return 0.1
