import os, base64, struct, requests, json
keys=[(k,v) for k,v in sorted(os.environ.items()) if "GEMINI" in k and v]
def wav(pcm, sr=24000):
    return b'RIFF'+struct.pack('<I',36+len(pcm))+b'WAVEfmt '+struct.pack('<IHHIIHH',16,1,1,sr,sr*2,2,16)+b'data'+struct.pack('<I',len(pcm))+pcm
def find(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in('data','audio','inline_data','inlineData') and isinstance(v,str) and len(v)>2000: return v
            r=find(v)
            if r: return r
    elif isinstance(o,list):
        for v in o:
            r=find(v)
            if r: return r
txt="سلام! این یک تست صداست. کلیدهای جمنای وصل هستند."
os.makedirs("out",exist_ok=True)
for name,k in keys:
    H={'x-goog-api-key':k,'content-type':'application/json'}
    tries=[("interactions","gemini-3.8-flash-tts"),("classic","gemini-3.8-flash-tts"),("classic","gemini-2.5-flash-preview-tts")]
    for how,m in tries:
        if how=="interactions":
            body={'model':m,'input':[{'type':'user_input','content':[{'type':'text','text':txt,'annotations':[{'type':'speech_metadata','style':'Say cheerfully'}]}]}],'response_format':{'type':'audio','mime_type':'audio/wav'},'generation_config':{'speech_config':[{'voice':'Puck'}]}}
            r=requests.post('https://generativelanguage.googleapis.com/v1beta/interactions',headers=H,json=body,timeout=120)
        else:
            body={'contents':[{'parts':[{'text':'Say cheerfully:\n'+txt}]}],'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':'Puck'}}}}}
            r=requests.post(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',headers=H,json=body,timeout=120)
        try: j=r.json()
        except Exception: j={}
        a=find(j)
        if a:
            b=base64.b64decode(a)
            if not b.startswith(b'RIFF'): b=wav(b)
            open(f"out/test_{name}.wav","wb").write(b)
            print(name,how,m,"OK",r.status_code,len(b),"bytes",flush=True); break
        else:
            msg=(j.get('error',{}) or {}).get('message','')[:160] if isinstance(j,dict) else ''
            print(name,how,m,"FAIL",r.status_code,msg,flush=True)
