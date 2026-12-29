import os, time
from google import genai
from google.genai import types
keys = list(dict.fromkeys(v for k, v in sorted(os.environ.items()) if "GEMINI" in k and v)); log = open("vo/out/listen2.txt", "w")
V = ["Algenib", "Charon", "Enceladus", "Fenrir"]
part = lambda v: types.Part.from_bytes(data=open(f"vo/cut/{v}.wav", "rb").read(), mime_type="audio/wav")
def ask(tag, cont):
    for n in range(4):
        for m in ("gemini-3.6-flash", "gemini-3.8-flash", "gemini-3.5-flash", "gemini-3.7-flash"):
            for k in keys:
                try:
                    c = genai.Client(api_key=k, http_options={"timeout": 60000}); r = c.models.generate_content(model=m, contents=cont)
                    print("##", tag, m, r.text.replace("\n", " "), file=log, flush=True); return
                except Exception as e: print("fail", tag, m, str(e)[:60], file=log, flush=True); time.sleep(2)
for n in "123": ask("line1 take"+n, [part(f"F{n}a"), "Transcribe this short Persian clip exactly, in Persian script and in careful Latin phonetics, syllable by syllable. Is the word for car said as 'mashin' or 'mashino'?"])
c = []
for n in "123": c += [f"Take {n}:", part(f"F{n}b")]
ask("RANK", c + ["Three takes of the same Persian text. For each: transcribe in Latin phonetics, note any slurred or wrong word. Then rank for a chilling, menacing true-crime narrator with clear words."])
