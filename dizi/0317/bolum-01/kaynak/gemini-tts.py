import json, base64, sys, subprocess, urllib.request
model, voice, prompt, out = sys.argv[1:5]
body = {"contents":[{"parts":[{"text":prompt}]}],
        "generationConfig":{"responseModalities":["AUDIO"],
          "speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}
req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
      data=json.dumps(body).encode(), headers={"Content-Type":"application/json"})
d = json.load(urllib.request.urlopen(req, timeout=300))
pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
open(out+".pcm","wb").write(pcm)
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","s16le","-ar","24000","-ac","1","-i",out+".pcm",out],check=True)
