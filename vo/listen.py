import os, time
from google import genai
from google.genai import types
keys = list(dict.fromkeys(v for k, v in sorted(os.environ.items()) if "GEMINI" in k and v)); log = open("vo/out/listen.txt", "w")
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
for v in V: ask(v, [part(v), "Write exactly what you hear, word for word, in the language spoken, with start and end seconds for each phrase. Spell the brand name as it sounds, also in Latin letters. Note any word that a Tehrani Persian speaker would pronounce differently."])
c = []
for i, v in enumerate(V): c += [f"Take {i+1}:", part(v)]
ask("RANK", c + ["Four takes of one Persian line for a dark teaser. Rank them for: scary true-crime narrator feeling, deep voice, natural Tehrani accent, clear words. Be critical, name the weakness of each, and give the best one."])
