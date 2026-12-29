import os, time, base64, requests, wave
from google import genai
from google.genai import types
keys = list(dict.fromkeys(v for k, v in sorted(os.environ.items()) if "GEMINI" in k and v)); log = open("vo/out/line1.txt", "w")
def L(*a): print(*a, file=log, flush=True)
def find(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("data", "audio", "inline_data", "inlineData") and isinstance(v, str) and len(v) > 2000: return v
            r = find(v)
            if r: return r
    elif isinstance(o, list):
        for v in o:
            r = find(v)
            if r: return r
STYLE = "Native Tehrani Persian true-crime narrator, very deep, slow, close to the microphone, half whispered, cold and menacing"
T = {"a": "این همه ماشین؛ تیونینگ کردیم.", "b": "این همه ماشینْ، تیونینگ کردیم.", "c": "این همه ماشین... ما، تیونینگ کردیم.", "d": "این همه ماشینْ... تیونینگ کردیم. این بار... نوبتِ خودِمونه. سایتِ جدیدِ هوکاست. به‌زودی."}
T.pop("c")
ki = 0
for n, t in T.items():
    for take in (1, 2):
        for _ in range(8):
            try:
                body = {"model": "gemini-3.8-flash-tts", "input": [{"type": "user_input", "content": [{"type": "text", "text": t, "annotations": [{"type": "speech_metadata", "style": STYLE}]}]}], "response_format": {"type": "audio", "mime_type": "audio/wav"}, "generation_config": {"speech_config": [{"voice": "Fenrir"}]}}
                r = requests.post("https://generativelanguage.googleapis.com/v1beta/interactions", headers={"x-goog-api-key": keys[ki % len(keys)]}, json=body, timeout=120); a = find(r.json())
                if not a: raise RuntimeError(r.text[:120])
                b = base64.b64decode(a); f = f"vo/cut/L{n}{take}.wav"
                if b[:4] == b"RIFF": open(f, "wb").write(b)
                else:
                    with wave.open(f, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b)
                L("ok", f, len(b))
                for m in ("gemini-3.6-flash", "gemini-3.5-flash", "gemini-3.6-flash", "gemini-3.8-flash"):
                    try:
                        c = genai.Client(api_key=keys[ki % len(keys)], http_options={"timeout": 60000})
                        q = c.models.generate_content(model=m, contents=[types.Part.from_bytes(data=open(f, "rb").read(), mime_type="audio/wav"), "Transcribe exactly what is said, in careful Latin phonetics, syllable by syllable. Only the transcription."]); L("  heard", q.text.replace("\n", " ")); break
                    except Exception as e: L("  busy", str(e)[:50])
                break
            except Exception as e: L("fail", n, str(e)[:140]); ki += 1; time.sleep(3)
