import os, wave, sys
from google import genai
from google.genai import types
keys=[(k,v) for k,v in sorted(os.environ.items()) if "GEMINI" in k and v]
print("slots with a value:", [k for k,_ in keys], flush=True)
got=False
for i,(name,k) in enumerate(keys):
    try:
        c=genai.Client(api_key=k)
        tts=[m.name.split("/")[-1] for m in c.models.list() if "tts" in m.name.lower()]
        allm=[m.name.split("/")[-1] for m in c.models.list()]
        print(name,"models ok; count",len(allm),"; audio-ish:",[x for x in allm if "audio" in x or "tts" in x or "native" in x or "live" in x],flush=True)
        tts=["gemini-2.5-flash-preview-tts","gemini-2.5-pro-preview-tts","gemini-3.1-flash-tts-preview","gemini-2.5-flash-tts"]
    except Exception as e:
        print(name,"LIST FAIL:",str(e)[:200],flush=True); continue
    for m in tts:
        try:
            r=c.models.generate_content(model=m,contents="Say in Persian, cheerful: سلام! این یک تست صداست.",
              config=types.GenerateContentConfig(response_modalities=["AUDIO"],speech_config=types.SpeechConfig(voice_config=types.VoiceConfig(prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name="Puck")))))
            d=r.candidates[0].content.parts[0].inline_data.data
            os.makedirs("out",exist_ok=True)
            with wave.open(f"out/test_{name}_{m}.wav","wb") as w:
                w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(d)
            print(name,m,"TTS OK",len(d),"bytes",flush=True); got=True
        except Exception as e:
            print(name,m,"TTS FAIL:",str(e)[:250],flush=True)
print("RESULT", "some key works" if got else "NO key produced audio")
