# -*- coding: utf-8 -*-
"""Regenerate Orus lines with correct بِینُ‌المِلَلی, then have Gemini transcribe every line with word timings
and flag mispronunciations."""
import json, os, sys, time, wave
from google import genai
from google.genai import types
D = "teaser_audio/gem3"; os.makedirs(D, exist_ok=True)
log = open(f"{D}/log.txt", "w")
def L(*a): print(*a, file=log, flush=True)
keys = list(dict.fromkeys(v for k, v in sorted(os.environ.items()) if "GEMINI" in k and v))
LINES = {
 1: "زاهدان، میزبانِ رویدادی بزرگ در صنعتِ معدن!",
 2: "چهارمین نمایشگاهِ بِینُ‌المِلَلیِ معدن، صنعت، صنایعِ معدنی، فرآوریِ موادِ معدنی، فولاد، ماشین‌آلات و صنایعِ وابَسته.",
 3: "فرصتی برای دیدارِ فعالانِ معدن و فولادِ کشور، و آشنایی با تازه‌ترین توانمندی‌ها و فناوری‌ها.",
 4: "هفتم تا دهمِ بهمن‌ماهِ هزار و چهارصد و پنج، ساعتِ شانزده تا بیست و یک.",
 5: "محلِ دائمیِ نمایشگاه‌های بِینُ‌المِلَلیِ سیستان و بلوچستان، زاهدان.",
 6: "منتظرِ حضورِ گرمتان هستیم!",
}
STYLE = ("You are a native Iranian male TV commercial announcer. Read the Persian (Farsi) text below with perfect, natural "
         "standard Tehrani pronunciation, energetic, warm, confident and lively. Pronunciation notes: «بین‌المللی» is "
         "bey-nol-me-la-li (NOT bey-nal-mel-li); «وابسته» is vā-bas-te; «فرآوری» is far-ā-va-ri. "
         "Make a short natural pause after each comma. Read exactly this text, nothing else:\n\n")
ki = 0
for li in (2, 5):
    for attempt in range(len(keys) * 3):
        k = keys[ki % len(keys)]
        try:
            c = genai.Client(api_key=k, http_options={"api_version": "v1beta", "timeout": 120000})
            r = c.models.generate_content(model="gemini-2.5-flash-preview-tts", contents=STYLE + LINES[li],
                config=types.GenerateContentConfig(response_modalities=["AUDIO"], speech_config=types.SpeechConfig(
                    voice_config=types.VoiceConfig(prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name="Orus")))))
            d = next(p.inline_data.data for p in r.candidates[0].content.parts if getattr(p, "inline_data", None))
            with wave.open(f"{D}/Orus_{li}.wav", "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(d)
            L("tts ok", li); break
        except Exception as e:
            L("tts fail", li, str(e)[:150]); ki += 1; time.sleep(5)

Q = ("You are a strict native Persian voice director. The intended text is:\n«{txt}»\n"
     "Listen to the audio and answer ONLY JSON: {{\"words\": [[\"word\", start_seconds, end_seconds], ...] for every spoken word "
     "with accurate timings, \"mispronounced\": [list of words said wrongly or unnaturally, with how they sounded], "
     "\"matches_text\": true/false}}")
for li in range(1, 7):
    path = f"{D}/Orus_{li}.wav" if os.path.exists(f"{D}/Orus_{li}.wav") else f"teaser_audio/gem2/Orus_{li}.wav"
    data = open(path, "rb").read()
    done = False
    for model in ["gemini-3.8-flash", "gemini-3.7-flash", "gemini-3.6-flash", "gemini-3.5-flash", "gemini-4-hydrogen"]:
        for k in keys:
            try:
                c = genai.Client(api_key=k, http_options={"timeout": 90000})
                r = c.models.generate_content(model=model, contents=[types.Part.from_bytes(data=data, mime_type="audio/wav"),
                                                                     Q.format(txt=LINES[li])])
                open(f"{D}/check_{li}.json", "w").write(r.text); L("check ok", li, model, path); done = True; break
            except Exception as e:
                L("check fail", li, model, str(e)[:120]); time.sleep(2)
        if done: break
L("end")
