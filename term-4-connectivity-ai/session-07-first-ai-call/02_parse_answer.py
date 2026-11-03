# Term 4 - Session 07 - parse-e javab: candidates[0] -> content -> parts[0] -> text
# ejra dar terminal:  python 02_parse_answer.py
import requests
import json
import secrets

# address + esm-e model: gahi avaz mishavand (404 = esm-e model avaz shode)
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"

headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": secrets.GEMINI_API_KEY,
}

prompt = "Suggest three fun Persian names for a small two-wheeled robot. Answer in Persian, max 3 lines."

body = {
    "contents": [
        {"parts": [{"text": prompt}]}
    ]
}

r = requests.post(URL, headers=headers, data=json.dumps(body))
data = r.json()

# ghanun-e karagah (jalase 6): aval naghshe ra chap kon, bad tabaghe be tabaghe boro
answer = data["candidates"][0]["content"]["parts"][0]["text"]
print("---- javab-e AI ----")
print(answer)
