import cv2
import numpy as np
from google.cloud import vision
from google.oauth2 import service_account
import os

CRED_PATH = os.environ.get('GOOGLE_APPLICATION_CREDENTIALS','service-account.json')
creds = service_account.Credentials.from_service_account_file(CRED_PATH)
client = vision.ImageAnnotatorClient(credentials=creds)

def preprocess_image(path):
    img = cv2.imread(path)
    if img is None:
        return None
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)
    gray = cv2.medianBlur(gray, 3)
    _, bw = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return bw

def image_to_bytes(img_array):
    import io
    is_success, buffer = cv2.imencode('.jpg', img_array)
    return buffer.tobytes()

def process_image_file(path):
    pre = preprocess_image(path)
    if pre is None:
        return []
    content = image_to_bytes(pre)
    image = vision.Image(content=content)
    response = client.document_text_detection(image=image)
    text = response.full_text_annotation.text if response.full_text_annotation else ''
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return lines
