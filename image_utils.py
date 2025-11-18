import requests
from PIL import Image
from io import BytesIO

def load_image_from_url(url):
    r=requests.get(url)
    r.raise_for_status()
    return Image.open(BytesIO(r.content)).convert("RGB")
