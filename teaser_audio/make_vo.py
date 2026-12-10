# -*- coding: utf-8 -*-
"""Energetic Persian voice-over for the Zahedan expo teaser with Gemini TTS; tries every key and every TTS model."""
import os, sys, wave
from google import genai
from google.genai import types

LINES = [
 "زاهدان، میزبان رویدادی بزرگ در صنعت معدن!",
 "چهارمین نمایشگاه بین‌المللی معدن، صنعت، صنایع معدنی، فرآوری مواد معدنی، فولاد، ماشین‌آلات و صنایع وابسته.",
 "فرصتی برای دیدار فعالان معدن و فولاد کشور، و آشنایی با تازه‌ترین توانمندی‌ها و فناوری‌ها.",
 "هفتم تا دهم بهمن‌ماه هزار و چهارصد و پنج، ساعت شانزده تا بیست و یک.",
 "محل دائمی نمایشگاه‌های بین‌المللی سیستان و بلوچستان، زاهدان.",
 "منتظر حضور گرمتان هستیم!",
]
STYLE = ("Say this in Persian (Farsi) as an energetic, upbeat, enthusiastic TV commercial announcer for a big "
         "international industry exhibition: lively, bright, smiling, confident and fast-paced, clear standard Persian:\n\n")
VOICES = ["Puck", "Fenrir", "Orus"]
OUT = sys.argv[1] if len(sys.argv) > 1 else "teaser_audio/gem"
os.makedirs(OUT, exist_ok=True)
log = open(f"{OUT}/log.txt", "w")
keys = list(dict.fromkeys(v for k, v in sorted(os.environ.items()) if "GEMINI" in k and v))
print("keys:", len(keys), file=log, flush=True)
usable = []
for i, k in enumerate(keys):
    try:
        names = [m.name.split("/")[-1] for m in genai.Client(api_key=k).models.list()]
        tts = [n for n in names if "tts" in n.lower() or "audio" in n.lower() or "lyria" in n.lower() or "music" in n.lower()]
        print(f"key#{i}: {len(names)} models; audio-ish: {tts}", file=log, flush=True)
        for n in tts:
            if "tts" in n.lower():
                usable.append((i, k, n))
    except Exception as e:
        print(f"key#{i} list fail: {str(e)[:160]}", file=log, flush=True)
done = 0
for voice in VOICES:
    for i, k, model in usable:
        try:
            c = genai.Client(api_key=k)
            pcm = b""
            for li, line in enumerate(LINES):
                r = c.models.generate_content(model=model, contents=STYLE + line,
                    config=types.GenerateContentConfig(response_modalities=["AUDIO"],
                        speech_config=types.SpeechConfig(voice_config=types.VoiceConfig(
                            prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voice)))))
                d = r.candidates[0].content.parts[0].inline_data.data
                with wave.open(f"{OUT}/{voice}_{li+1}.wav", "wb") as w:
                    w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(d)
            print(f"OK {voice} with {model} key#{i}", file=log, flush=True)
            done += 1
            break
        except Exception as e:
            print(f"fail {voice} {model} key#{i}: {str(e)[:200]}", file=log, flush=True)
print("voices done:", done, file=log, flush=True)
