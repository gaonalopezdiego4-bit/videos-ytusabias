# Genera las voces de una historia: python3 tts.py <carpeta>
import json, base64, urllib.request, os, sys
V = {"nar": ("K3TeN3ZVK8WnOeJ0NYqZ", 0.55, 0.15), "celador": ("k8cFOyAg7B9qwBlDDNTC", 0.5, 0.2),
     "mateo": ("15bJsujCI3tcDWeoZsQP", 0.4, 0.35), "gloria": ("wAYEahsBfCwardPsJGC0", 0.35, 0.35),
     "kevin": ("15bJsujCI3tcDWeoZsQP", 0.35, 0.45), "sofi": ("rEVYTKPqwSMhytFPayIb", 0.4, 0.35),
     "hernando": ("k8cFOyAg7B9qwBlDDNTC", 0.45, 0.3), "juanes": ("CPv3Zr3CQCqE4ZzuCgBP", 0.45, 0.3),
     "profe": ("zl7szWVBXnpgrJmAalgz", 0.45, 0.3)}
d0 = sys.argv[1]
for k, who, t in json.load(open(f"{d0}/lineas.json")):
    if os.path.exists(f"{d0}/audio/{k}.json"): continue
    vid, stab, sty = V[who]
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps",
        data=json.dumps({"text": t, "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": stab, "similarity_boost": 0.8, "style": sty}}).encode(),
        headers={"xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "x"), "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(req))
    open(f"{d0}/audio/{k}.mp3", "wb").write(base64.b64decode(d["audio_base64"]))
    json.dump(d["alignment"], open(f"{d0}/audio/{k}.json", "w"))
    print(k, round(d["alignment"]["character_end_times_seconds"][-1], 2))
