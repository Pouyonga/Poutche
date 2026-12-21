import json,base64,urllib.request,sys
V=sys.argv[1]; lines=json.load(open('script.json'))
text=" ".join(lines)
body=json.dumps({"text":text,"model_id":"eleven_multilingual_v2","voice_settings":{"stability":0.45,"similarity_boost":0.8,"style":0.25,"use_speaker_boost":True}}).encode()
r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps?output_format=mp3_44100_192",data=body,headers={"Content-Type":"application/json","xi-api-key":"dummy"})
d=json.load(urllib.request.urlopen(r))
open(sys.argv[2]+'.mp3','wb').write(base64.b64decode(d['audio_base64']))
json.dump({"text":text,"al":d['alignment']},open(sys.argv[2]+'.json','w'),ensure_ascii=False)
a=d['alignment']; print(sys.argv[2], a['character_end_times_seconds'][-1])
