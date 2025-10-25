from fuzzywuzzy import process
import os
import re

ROSTER_PATH = os.environ.get('ROSTER_PATH', 'samples/sample_roster.csv')

try:
    with open(ROSTER_PATH, encoding='utf-8') as f:
        ROSTER = [r.strip() for r in f.read().splitlines() if r.strip()]
except Exception:
    ROSTER = []

def normalize_ar(text):
    t = text.strip()
    t = re.sub(r'[\u0617-\u061A\u064B-\u0652]', '', t)
    t = re.sub('[إأآا]', 'ا', t)
    t = t.replace('ى', 'ي')
    t = t.replace('ؤ', 'و').replace('ئ', 'ي')
    t = re.sub('\s+', ' ', t)
    return t

def match_names(lines, threshold=65):
    matches = []
    for ln in lines:
        nln = normalize_ar(ln)
        if not ROSTER:
            matches.append((ln, ln, 0))
            continue
        best, score = process.extractOne(nln, ROSTER)
        if score >= threshold:
            matches.append((ln, best, score))
        else:
            matches.append((ln, ln, score))
    return matches
