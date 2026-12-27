# Term 4 - Session 07 - chat ba AI dar terminal (roye COMPUTER)
# baraye khorooj: benevis exit
# note: in chat hafeze nadarad - har soal yek tamas-e taze ast!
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

def ask_ai(prompt):
    # yek tamas-e kamel: body -> POST -> parse; javab-e matni bar migardanad
    body = {
        "contents": [
            {"parts": [{"text": prompt}]}
        ],
        "safetySettings": SAFETY,
    }
    r = requests.post(URL, headers=headers, data=json.dumps(body))
    data = r.json()
    try:
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except KeyError:
        # javab shekl-e adi nadasht (khata ya filter-e imeni) - naghshe ra neshan bede
        return "javab-e ghabel-e khandan nagereftam! status: " + str(r.status_code)

print("=== AIRO AI chat ===")
print("soalet ra benevis va Enter bezan (khorooj: exit)")

running = True
while running:
    question = input("to: ")
    if question == "exit":
        running = False
        print("khodahafez! ta jalase-ye bad.")
    else:
        answer = ask_ai(question)
        print("AI:", answer)
        print()
