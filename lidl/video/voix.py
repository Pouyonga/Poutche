# Voix off ElevenLabs (Nicolas, eleven_v4) : une section du SCRIPT.md = un mp3 + son alignement ; puis words.json (temps cumulés).
import os, re, json, base64, subprocess, sys, time, urllib.request
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
VOICE, MODEL = "aQROLel5sQbj1vuIVi6B", "eleven_v4"
txt = open(f"{D}/SCRIPT.md").read().split("\n---")[0]
secs = []
for m in re.finditer(r"^## (\d+)\. (.+?)\n(.*?)(?=^## |\Z)", txt, re.S | re.M):
    secs.append({"section": int(m[1]), "head": f"{m[1]}. {m[2]}", "text": " ".join(l.strip() for l in m[3].strip().splitlines() if l.strip())})
json.dump(secs, open(f"{D}/sections.json", "w"), ensure_ascii=False, indent=1)
print(sum(len(s["text"]) for s in secs), "caractères")
if "--dry" in sys.argv: sys.exit()
for s in secs:
    n = s["section"]; mp3 = f"{D}/voix/s{n}.mp3"
    if os.path.exists(mp3): continue
    prev = secs[n - 2]["text"][-300:] if n > 1 else ""
    body = json.dumps({"text": s["text"], "model_id": MODEL, "previous_text": prev}).encode()
    for k in range(4):
        try:
            req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128",
                                         body, {"xi-api-key": "proxy-injected", "Content-Type": "application/json"})
            r = json.load(urllib.request.urlopen(req, timeout=300)); break
        except Exception as e:
            print("retry", n, e); time.sleep(5 * (k + 1))
    else: sys.exit("échec section %d" % n)
    open(mp3, "wb").write(base64.b64decode(r["audio_base64"]))
    json.dump(r["alignment"], open(f"{D}/voix/s{n}.json", "w"), ensure_ascii=False)
    print("ok", n)
# words.json : [section, mot, début, fin] en temps cumulé (sections bout à bout)
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
words, off, starts = [], 0.0, {}
for s in secs:
    n = s["section"]; a = json.load(open(f"{D}/voix/s{n}.json")); starts[n] = off
    cur, t0, t1 = "", None, None
    for ch, b, e in zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]):
        if ch.isspace():
            if cur: words.append([n, cur, round(off + t0, 3), round(off + t1, 3)]); cur = ""
            continue
        if not cur: t0 = b
        cur += ch; t1 = e
    if cur: words.append([n, cur, round(off + t0, 3), round(off + t1, 3)])
    off += dur(f"{D}/voix/s{n}.mp3")
json.dump(words, open(f"{D}/words.json", "w"), ensure_ascii=False)
json.dump(starts, open(f"{D}/starts.json", "w"))
print("durée voix", round(off, 1), "s,", len(words), "mots")
