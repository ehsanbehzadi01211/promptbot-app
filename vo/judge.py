# -*- coding: utf-8 -*-
"""Dark crime-documentary narration, a few voices, then Gemini listens to each take and checks it."""
import os, json, time, wave
from google import genai
from google.genai import types
D = "vo/out"; os.makedirs(D, exist_ok=True); log = open(D + "/judge.txt", "a")
def L(*a): print(*a, file=log, flush=True); print(*a, flush=True)
keys = list(dict.fromkeys(v for k, v in sorted(os.environ.items()) if "GEMINI" in k and v)); L("keys", len(keys))
TEXT = "این همه ماشین... تیونینگ کردیم.\n\n\nاین بار... نوبتِ خودِمونه.\n\n\nسایتِ جدیدِ هوکاست.\n\n\nبه‌زودی."
Q = ("You are a strict native Persian voice director. Intended text: «" + TEXT.replace("\n", " ") + "». Listen and answer ONLY compact JSON: {\"transcript\":..., "
     "\"mispronounced\":[words and how they sounded], \"native_accent\":1-10, \"scary_crime_mood\":1-10, \"clarity\":1-10, \"phrases\":[[phrase,start_s,end_s],...]}")
import sys
for f in sys.argv[1:]:
    done = False
    for m in ("gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.5-flash"):
        for k in keys[:4]:
            try:
                c = genai.Client(api_key=k, http_options={"timeout": 60000}); r = c.models.generate_content(model=m, contents=[types.Part.from_bytes(data=open(f, "rb").read(), mime_type="audio/wav"), Q])
                L("judge", f, r.text.replace("\n", " ")); done = True; break
            except Exception as e: L("judge fail", m, str(e)[:90]); time.sleep(2)
        if done: break
