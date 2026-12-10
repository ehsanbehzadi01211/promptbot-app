# -*- coding: utf-8 -*-
"""Re-voice the Zahedan expo teaser with Gemini TTS: several voices, correct pronunciation of وابسته (vābasteh)."""
import os, sys, time, wave
from google import genai
from google.genai import types

OUT = sys.argv[1] if len(sys.argv) > 1 else "teaser_audio/gem2"
os.makedirs(OUT, exist_ok=True)
log = open(f"{OUT}/log.txt", "w")
def L(*a): print(*a, file=log, flush=True)
LINES = [
 "زاهدان، میزبانِ رویدادی بزرگ در صنعتِ معدن!",
 "چهارمین نمایشگاهِ بین‌المللیِ معدن، صنعت، صنایعِ معدنی، فرآوریِ موادِ معدنی، فولاد، ماشین‌آلات و صنایعِ وابَسته.",
 "فرصتی برای دیدارِ فعالانِ معدن و فولادِ کشور، و آشنایی با تازه‌ترین توانمندی‌ها و فناوری‌ها.",
 "هفتم تا دهمِ بهمن‌ماهِ هزار و چهارصد و پنج، ساعتِ شانزده تا بیست و یک.",
 "محلِ دائمیِ نمایشگاه‌های بین‌المللیِ سیستان و بلوچستان، زاهدان.",
 "منتظرِ حضورِ گرمتان هستیم!",
]
STYLE = ("You are a native Iranian male TV commercial announcer. Read the Persian (Farsi) text below with perfect, natural "
         "standard Tehrani pronunciation, energetic, warm, confident and lively, like a big exhibition advertisement. "
         "Pronunciation notes: «وابَسته» is pronounced vā-bas-te (stress on the last syllable, NOT vā-be-ste); "
         "«بین‌المللی» is bey-nol-melal-i; «فرآوری» is far-ā-va-ri. Read exactly this text, nothing else:\n\n")
MODEL = "gemini-2.5-flash-preview-tts"
VOICES = ["Orus", "Charon", "Fenrir", "Alnilam"]
keys = list(dict.fromkeys(v for k, v in sorted(os.environ.items()) if "GEMINI" in k and v))
L("keys:", len(keys))
ki = 0
for voice in VOICES:
    ok = True
    for li, line in enumerate(LINES):
        for attempt in range(len(keys) * 2):
            k = keys[ki % len(keys)]
            try:
                c = genai.Client(api_key=k, http_options={"api_version": "v1beta"})
                r = c.models.generate_content(model=MODEL, contents=STYLE + line, config=types.GenerateContentConfig(
                    response_modalities=["AUDIO"], speech_config=types.SpeechConfig(voice_config=types.VoiceConfig(
                        prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voice)))))
                d = next(p.inline_data.data for p in r.candidates[0].content.parts if getattr(p, "inline_data", None))
                with wave.open(f"{OUT}/{voice}_{li+1}.wav", "wb") as w:
                    w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(d)
                break
            except Exception as e:
                L(f"{voice} line{li+1} key#{ki % len(keys)}: {str(e)[:140]}")
                ki += 1; time.sleep(3)
        else:
            ok = False; break
    L("voice", voice, "OK" if ok else "INCOMPLETE")
L("end")
