from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import JSONResponse
from ocr import process_image_file
from sheets import append_attendance_rows
from matcher import match_names
import shutil, os
from datetime import datetime

app = FastAPI()
UPLOAD_DIR = 'uploads'
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post('/upload')
async def upload_scan(site: str = Form(...), file: UploadFile = File(...)):
    filename = f"{datetime.utcnow().strftime('%Y%m%d%H%M%S')}_{file.filename}"
    path = os.path.join(UPLOAD_DIR, filename)
    with open(path, 'wb') as f:
        shutil.copyfileobj(file.file, f)

    ocr_lines = process_image_file(path)
    matches = match_names(ocr_lines)

    rows = []
    ts = datetime.utcnow().isoformat()
    for orig, matched, score in matches:
        rows.append([ts, orig, matched, int(score), site])

    append_attendance_rows(site, rows)

    return JSONResponse({"status":"ok","rows_added":len(rows),"matches":matches})
