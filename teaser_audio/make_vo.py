# -*- coding: utf-8 -*-
"""Gemini voice-over + music for the Zahedan expo teaser. Probes which request shape the keys accept, then generates."""
import asyncio, os, sys, wave, traceback
from google import genai
from google.genai import types

OUT = sys.argv[1] if len(sys.argv) > 1 else "teaser_audio/gem"
os.makedirs(OUT, exist_ok=True)
log = open(f"{OUT}/log.txt", "w")
def L(*a): print(*a, file=log, flush=True)

LINES = [
 "زاهدان، میزبان رویدادی بزرگ در صنعت معدن!",
 "چهارمین نمایشگاه بین‌المللی معدن، صنعت، صنایع معدنی، فرآوری مواد معدنی، فولاد، ماشین‌آلات و صنایع وابسته.",
 "فرصتی برای دیدار فعالان معدن و فولاد کشور، و آشنایی با تازه‌ترین توانمندی‌ها و فناوری‌ها.",
 "هفتم تا دهم بهمن‌ماه هزار و چهارصد و پنج، ساعت شانزده تا بیست و یک.",
 "محل دائمی نمایشگاه‌های بین‌المللی سیستان و بلوچستان، زاهدان.",
 "منتظر حضور گرمتان هستیم!",
]
STYLE = ("Read aloud in Persian (Farsi) as an energetic, upbeat, enthusiastic TV commercial announcer for a big "
         "international industry exhibition: lively, bright, smiling, confident, fast-paced, clear standard Persian. "
         "Say exactly this text:\n\n")
keys = list(dict.fromkeys(v for k, v in sorted(os.environ.items()) if "GEMINI" in k and v))
L("keys:", len(keys))

def save(path, pcm, rate=24000, ch=1):
    with wave.open(path, "wb") as w:
        w.setnchannels(ch); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)

def audio_of(r):
    for p in r.candidates[0].content.parts:
        if getattr(p, "inline_data", None) and p.inline_data.data:
            return p.inline_data.data, p.inline_data.mime_type
    return None, None

TTS_MODELS = ["gemini-2.5-flash-preview-tts", "gemini-2.5-pro-preview-tts", "gemini-2.5-flash-tts",
              "gemini-3-flash-tts", "gemini-3.5-flash-tts", "gemini-omni-flash-preview", "gemini-3.8-flash"]
VOICE = "Puck"
working = None
for ver in ["v1beta", "v1alpha", None]:
    for model in TTS_MODELS:
        for ki, k in enumerate(keys):
            for with_speech in (True, False):
                try:
                    c = genai.Client(api_key=k, http_options={"api_version": ver} if ver else None)
                    cfg = dict(response_modalities=["AUDIO"])
                    if with_speech:
                        cfg["speech_config"] = types.SpeechConfig(voice_config=types.VoiceConfig(
                            prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=VOICE)))
                    r = c.models.generate_content(model=model, contents=STYLE + LINES[0],
                                                  config=types.GenerateContentConfig(**cfg))
                    d, mt = audio_of(r)
                    if d:
                        L(f"WORKS ver={ver} model={model} key#{ki} speech={with_speech} mime={mt}")
                        working = (ver, model, ki, with_speech); break
                    L(f"no audio ver={ver} {model} key#{ki} speech={with_speech}")
                except Exception as e:
                    L(f"fail ver={ver} {model} key#{ki} speech={with_speech}: {str(e)[:170]}")
                    if "not found" in str(e).lower() or "404" in str(e): break
            if working: break
        if working: break
    if working: break

if working:
    ver, model, ki, with_speech = working
    c = genai.Client(api_key=keys[ki], http_options={"api_version": ver} if ver else None)
    for voice in (["Puck", "Fenrir", "Orus"] if with_speech else ["default"]):
        try:
            for li, line in enumerate(LINES):
                cfg = dict(response_modalities=["AUDIO"])
                if with_speech:
                    cfg["speech_config"] = types.SpeechConfig(voice_config=types.VoiceConfig(
                        prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voice)))
                r = c.models.generate_content(model=model, contents=STYLE + line, config=types.GenerateContentConfig(**cfg))
                d, mt = audio_of(r)
                save(f"{OUT}/{voice}_{li+1}.wav", d)
            L("voice done", voice)
        except Exception as e:
            L("voice fail", voice, str(e)[:200])

# music via Lyria RealTime (live websocket), ~45 s
async def music():
    for ki, k in enumerate(keys):
        try:
            c = genai.Client(api_key=k, http_options={"api_version": "v1alpha"})
            buf = bytearray()
            async with c.aio.live.music.connect(model="models/lyria-realtime-exp") as s:
                await s.set_weighted_prompts(prompts=[types.WeightedPrompt(
                    text="epic cinematic corporate trailer, powerful drums, deep bass pulses, rising strings and brass, inspiring industrial energy", weight=1.0)])
                await s.set_music_generation_config(config=types.LiveMusicGenerationConfig(bpm=110, temperature=1.0))
                await s.play()
                async def rx():
                    async for m in s.receive():
                        if m.server_content and m.server_content.audio_chunks:
                            buf.extend(m.server_content.audio_chunks[0].data)
                        if len(buf) >= 48000 * 2 * 2 * 46:
                            return
                await asyncio.wait_for(rx(), timeout=120)
            save(f"{OUT}/music.wav", bytes(buf), rate=48000, ch=2)
            L(f"music OK key#{ki} {len(buf)/(48000*4):.1f}s"); return
        except Exception as e:
            L(f"music fail key#{ki}: {str(e)[:200]}")
try:
    asyncio.run(music())
except Exception as e:
    L("music crash", str(e)[:200])
L("end")
