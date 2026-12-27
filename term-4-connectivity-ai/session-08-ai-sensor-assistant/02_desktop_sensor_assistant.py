# Term 4 - Session 08 - dastyar-e sensori v1 (roye COMPUTER, na ESP32!)
# ejra dar terminal:  python 02_desktop_sensor_assistant.py
# adad-ha ra az Shell-e bord (ya dashboard-e jalase 4) bekhan va inja type kon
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

print("=== AIRO sensor assistant v1 ===")
temp = input("dama (C): ")
hum = input("rotubat (%): ")
light = input("noor (%): ")

temp_num = int(temp)   # input hamishe RESHTE midahad (jalase 7!) - baraye moghayese adad lazem ast
if temp_num > 35:
    print("hoshdar-e mahali: kheyli garm ast!")

# dastoor-e pokht-e prompt: naghsh + dade + khaste + ghaleb
prompt = f"""You are a friendly home assistant for a teenage robotics student.
Sensor data from the student's room right now:
- temperature: {temp} C
- humidity: {hum} %
- light level: {light} %
Write a short warm report about the room in simple Persian
(maximum 3 sentences) and end with one practical tip."""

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
    print("---- gozaresh-e dastyar ----")
    print(report)
except KeyError:
    print("javab-e ghabel-e khandan nagereftam! status:", r.status_code)
    print(r.text)
