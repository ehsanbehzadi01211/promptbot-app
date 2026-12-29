# -*- coding: utf-8 -*-
"""Dark crime-documentary narration, a few voices, then Gemini listens to each take and checks it."""
import os, json, time, wave
from google import genai
from google.genai import types
D = "vo/out"; os.makedirs(D, exist_ok=True); log = open(D + "/log.txt", "w")
def L(*a): print(*a, file=log, flush=True); print(*a, flush=True)
keys = list(dict.fromkeys(v for k, v in sorted(os.environ.items()) if "GEMINI" in k and v)); L("keys", len(keys))
TEXT = "این همه ماشین... تیونینگ کردیم.\n\n\nاین بار... نوبتِ خودِمونه.\n\n\nسایتِ جدیدِ هوکاست.\n\n\nبه‌زودی."
STYLE = ("You are a native Iranian male narrator of a true-crime documentary and dark thriller trailers. Read the Persian (Farsi) text below in natural "
  "Tehrani pronunciation. Delivery: very deep chest voice, slow, close to the microphone, half whispered, cold and menacing, as if revealing a crime in a dark room. "
  "Never cheerful, never like an advertisement. Leave a full two-second silence between the paragraphs, and a short tense pause at each ellipsis. The last word is the darkest, almost a threat. "
  "Pronunciation: «این همه» in hame; «تیونینگ» tyuning (English 'tuning'); «خودمونه» kho-de-mu-ne; «هوکاست» hoo-kāst; «به‌زودی» be-zu-di. Read exactly this text, nothing else:\n\n")
ki = 0; made = []
for v in ("Algenib", "Charon", "Enceladus", "Fenrir"):
    ok = False
    for m in ("gemini-3.8-flash-tts", "gemini-2.5-pro-preview-tts", "gemini-2.5-flash-preview-tts"):
        for _ in range(len(keys)):
            try:
                c = genai.Client(api_key=keys[ki % len(keys)], http_options={"api_version": "v1beta", "timeout": 90000})
                r = c.models.generate_content(model=m, contents=STYLE + TEXT, config=types.GenerateContentConfig(response_modalities=["AUDIO"],
                    speech_config=types.SpeechConfig(voice_config=types.VoiceConfig(prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=v)))))
                d = next(p.inline_data.data for p in r.candidates[0].content.parts if getattr(p, "inline_data", None)); f = f"{D}/{v}.wav"
                if d[:4] == b"RIFF": open(f, "wb").write(d)
                else:
                    with wave.open(f, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(d)
                L("ok", v, m, len(d)); ok = True; made.append(f); break
            except Exception as e: L("fail", v, m, str(e)[:110]); ki += 1; time.sleep(2)
        if ok: break
Q = ("You are a strict native Persian voice director. Intended text: «" + TEXT.replace("\n", " ") + "». Listen and answer ONLY compact JSON: {\"transcript\":..., "
     "\"mispronounced\":[words and how they sounded], \"native_accent\":1-10, \"scary_crime_mood\":1-10, \"clarity\":1-10, \"phrases\":[[phrase,start_s,end_s],...]}")
for f in made:
    done = False
    for m in ("gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.5-flash"):
        for k in keys[:4]:
            try:
                r = genai.Client(api_key=k, http_options={"timeout": 60000}).models.generate_content(model=m, contents=[types.Part.from_bytes(data=open(f, "rb").read(), mime_type="audio/wav"), Q])
                L("judge", f, r.text.replace("\n", " ")); done = True; break
            except Exception as e: L("judge fail", m, str(e)[:90]); time.sleep(2)
        if done: break
