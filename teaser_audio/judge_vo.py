# -*- coding: utf-8 -*-
"""Ask Gemini to listen to each candidate voice-over line and judge Persian pronunciation and delivery."""
import json, os, sys, time
from google import genai
from google.genai import types
D = "teaser_audio/gem2"
keys = list(dict.fromkeys(v for k, v in sorted(os.environ.items()) if "GEMINI" in k and v))
out = open(f"{D}/judge.txt", "w")
Q = ("You are a strict native Persian (Farsi) voice director. Listen to this voice-over. 1) Transcribe exactly what is said in Persian. "
     "2) Is «وابسته» pronounced correctly as vābasteh? (yes/no/not present) 3) Any mispronounced words? list them. "
     "4) Rate 1-10: native-sounding Persian accent, energy/enthusiasm, clarity. Answer as compact JSON with keys "
     "transcript, vabasteh_ok, mistakes, accent, energy, clarity.")
for voice in ["Orus", "Charon", "Fenrir", "Alnilam"]:
    for li in (2,):
        data = open(f"{D}/{voice}_{li}.wav", "rb").read()
        for attempt in range(len(keys)):
            k = keys[attempt % len(keys)]
            try:
                c = genai.Client(api_key=k, http_options={"timeout": 60000})
                r = c.models.generate_content(model="gemini-2.5-flash", contents=[
                    types.Part.from_bytes(data=data, mime_type="audio/wav"), Q])
                print(voice, li, r.text.replace("\n", " ")[:900], file=out, flush=True); break
            except Exception as e:
                print(voice, li, "ERR", str(e)[:150], file=out, flush=True); time.sleep(4)
