# Term 4 - Session 08 - dastyar-e sadegh: context + ghanun-e sedaghat dar prompt
# ejra dar terminal:  python 03_desktop_assistant_honest.py
import requests
import json
import secrets

# address + esm-e model: gahi avaz mishavand (404 = esm-e model avaz shode)
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"

headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": secrets.GEMINI_API_KEY,
}

# filtr-e imeni-ye Gemini: sakht-giri-tarin halat (jalase 7)
SAFETY = [
    {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_LOW_AND_ABOVE"},
    {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_LOW_AND_ABOVE"},
    {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_LOW_AND_ABOVE"},
    {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_LOW_AND_ABOVE"},
]

print("=== AIRO sensor assistant - honest edition ===")
temp = input("dama (C): ")
hum = input("rotubat (%): ")
light = input("noor (%): ")
saat = input("saat-e alan (mesalan 21:30): ")
makan = input("sensor kojast? (mesalan: otagh, zir-e cheragh-e motalee): ")

# context + do ghanun-e sedaghat = darman-e hallucination
prompt = f"""You are a careful home assistant for a teenage robotics student.
Sensor data from INSIDE the student's room right now:
- local time: {saat}
- sensor location: {makan}
- temperature: {temp} C
- humidity: {hum} %
- light level: {light} % (indoor light - lamps count too!)
Rules:
- Use ONLY the data above. Do not guess anything else.
- If something cannot be known from this data, say so honestly.
Write a short report in simple Persian (maximum 3 sentences)
and end with one practical tip."""

body = {
    "contents": [
        {"parts": [{"text": prompt}]}
    ],
    "safetySettings": SAFETY,
}

print("dar hale gereftan-e gozaresh...")
r = requests.post(URL, headers=headers, data=json.dumps(body))
data = r.json()
try:
    report = data["candidates"][0]["content"]["parts"][0]["text"]
    print()
    print("---- gozaresh-e dastyar-e sadegh ----")
    print(report)
except KeyError:
    print("javab-e ghabel-e khandan nagereftam! status:", r.status_code)
    print(r.text)
