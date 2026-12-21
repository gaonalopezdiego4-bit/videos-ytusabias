import json,base64,urllib.request,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
V={"nar":("K3TeN3ZVK8WnOeJ0NYqZ",0.55,0.15),"abuela":("wAYEahsBfCwardPsJGC0",0.45,0.3),
   "mama":("zl7szWVBXnpgrJmAalgz",0.5,0.25),"andres":("15bJsujCI3tcDWeoZsQP",0.35,0.5),"ruana":("wAYEahsBfCwardPsJGC0",0.3,0.4)}
for k,who,t in json.load(open("lineas.json")):
    if os.path.exists(f"audio/{k}.json"): continue
    vid,stab,sty=V[who]
    req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps",
      data=json.dumps({"text":t,"model_id":"eleven_multilingual_v2","voice_settings":{"stability":stab,"similarity_boost":0.8,"style":sty}}).encode(),
      headers={"xi-api-key":os.environ.get("ELEVENLABS_API_KEY","x"),"Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(req))
    open(f"audio/{k}.mp3","wb").write(base64.b64decode(d["audio_base64"]))
    json.dump(d["alignment"],open(f"audio/{k}.json","w"))
    print(k,round(d["alignment"]["character_end_times_seconds"][-1],2))
