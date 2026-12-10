# -*- coding: utf-8 -*-
"""Persian voice-over for the Zahedan mining expo teaser, with Gemini TTS. Tries every key in env."""
import os, sys, wave, time
from google import genai
from google.genai import types

TEXT = ("زاهدان، میزبان رویدادی بزرگ در صنعت معدن. "
        "چهارمین نمایشگاه بین‌المللی معدن، صنعت، صنایع معدنی، فرآوری مواد معدنی، فولاد، ماشین‌آلات و صنایع وابسته. "
        "فرصتی برای دیدار فعالان معدن و فولاد کشور، و آشنایی با تازه‌ترین توانمندی‌ها و فناوری‌ها. "
        "هفتم تا دهم بهمن‌ماه هزار و چهارصد و پنج، از ساعت شانزده تا بیست و یک. "
        "محل دائمی نمایشگاه‌های بین‌المللی سیستان و بلوچستان، زاهدان. "
        "منتظر حضور گرمتان هستیم.")
STYLE = ("Read the following Persian (Farsi) text as a professional male TV announcer for a big industrial "
         "exhibition teaser: deep, confident, warm and energetic, cinematic, clear standard Tehrani Persian pronunciation, "
         "medium pace with short dramatic pauses between sentences:\n\n")
VOICES = ["Charon", "Alnilam"]
MODELS = []
try:
    _c = genai.Client(api_key=[v for k, v in sorted(os.environ.items()) if "GEMINI" in k and v][0])
    _all = list(_c.models.list())
    MODELS = [m.name.split("/")[-1] for m in _all if "tts" in m.name.lower() or "audio" in m.name.lower()]
    MODELS += ["gemini-omni-flash-preview", "gemini-3.8-flash", "gemini-4-hydrogen", "gemini-3.5-flash"]
    ALL_NAMES = [m.name for m in _all]
except Exception as e:
    ALL_NAMES = ["list failed: " + str(e)[:200]]
OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(OUT, exist_ok=True)
keys = [v for k, v in sorted(os.environ.items()) if "GEMINI" in k and v]
keys = list(dict.fromkeys(keys))
log = open(f"{OUT}/log.txt", "w")
print("keys:", len(keys), file=log, flush=True)
print("ALL:", ALL_NAMES, file=log, flush=True)
print("TRY:", MODELS, file=log, flush=True)

for voice in VOICES:
    done = False
    for model in MODELS:
        for i, key in enumerate(keys):
            try:
                c = genai.Client(api_key=key)
                r = c.models.generate_content(
                    model=model, contents=STYLE + TEXT,
                    config=types.GenerateContentConfig(
                        response_modalities=["AUDIO"],
                        speech_config=types.SpeechConfig(voice_config=types.VoiceConfig(
                            prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voice)))))
                pcm = r.candidates[0].content.parts[0].inline_data.data
                with wave.open(f"{OUT}/vo_{voice}.wav", "wb") as w:
                    w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
                print(f"OK {voice} {model} key#{i} {len(pcm)/48000:.1f}s", file=log, flush=True)
                done = True
                break
            except Exception as e:
                if "API_KEY" in str(e) or "quota" in str(e).lower() or "429" in str(e):
                    pass
                print(f"fail {voice} {model} key#{i}: {str(e)[:200]}", file=log, flush=True)
                time.sleep(1)
        if done:
            break

# list music-capable models for later
try:
    c = genai.Client(api_key=keys[0])
    names = [m.name for m in c.models.list() if "lyria" in m.name or "music" in m.name or "tts" in m.name]
    print("models:", names, file=log, flush=True)
except Exception as e:
    print("list fail", str(e)[:200], file=log, flush=True)
