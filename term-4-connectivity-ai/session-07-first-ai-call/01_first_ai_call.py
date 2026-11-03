# Term 4 - Session 07 - avalin tamas ba AI (roye COMPUTER, na ESP32!)
# ejra dar terminal:  python 01_first_ai_call.py
# pish-niaz: pip install requests  +  file-e secrets.py kenar-e hamin file
import requests
import json
import secrets

# address + esm-e model: gahi avaz mishavand (404 = esm-e model avaz shode)
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"

headers = {
    "Content-Type": "application/json",        # mohtavaye baste JSON ast
    "x-goog-api-key": secrets.GEMINI_API_KEY,  # kelid az khane-ye amn - hargez mostaghim nanevis!
}

# prompt = sefaresh-e daghigh-e to be AI
prompt = "You are a friendly robot. Say hello to a teenage robotics student in one short Persian sentence."

# body = name-ye ma dar ghaleb-e Gemini: dictionary-e too dar too (jalase 6!)
body = {
    "contents": [
        {"parts": [{"text": prompt}]}
    ]
}

print("dar hale ferestadan-e sefaresh (POST)...")
r = requests.post(URL, headers=headers, data=json.dumps(body))
print(f"status code: {r.status_code}")
print("---- matn-e kham-e pasokh ----")
print(r.text)
