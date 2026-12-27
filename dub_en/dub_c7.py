"""Assembla la traccia audio inglese di SPECIALE NATALE.
python3 dub_c7.py check   -> trascrive le prese e sceglie le migliori (scrive choice.json)
python3 dub_c7.py build   -> costruisce le scene e la traccia completa"""
import sys, os, json, glob, subprocess, difflib, re, numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/peratoons/dub_en'); from lines_c7 import T
P = '/home/claude/peratoons'; RAW = f'{P}/dub_en/raw'; W = f'{P}/dub_en/c7'; os.makedirs(W, exist_ok=True)
REPO = '/home/claude/ridiridi-media'; C7 = f'{P}/comp7'
ORDER = open(f'{C7}/order.txt').read().split(); EPMAP = json.load(open(f'{C7}/map_ep.json'))
OLD = {k for k, v in T.items() if len(v[0]) == 5}
FILL = {'uh', 'um', 'uhm', 'ah', 'oh', 'ooh', 'aaah', 'aah', 'shh', 'shhh', 'hmm', 'ehm', 'ho'}
NUM = {'10': 'ten', '9': 'nine', '8': 'eight', '3': 'three', '2': 'two', '1': 'one'}
def norm(s): return [NUM.get(x, x) for x in re.sub(r'[^a-z0-9 ]', ' ', s.lower().replace("'", '')).split() if x not in FILL]
def sim(a, b): return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()
def env(x, sr):
    h = int(sr * .02); n = len(x) // h
    return np.array([np.sqrt(np.mean(x[i * h:(i + 1) * h] ** 2)) for i in range(n)]), h
def bounds(x, sr):
    e, h = env(x, sr); th = .04 * e.max(); v = np.where(e > th)[0]
    return max(0, v[0] * h - int(.05 * sr)), min(len(x), (v[-1] + 1) * h + int(.12 * sr)), e, th, h
def gaps(x, sr):
    a, b, e, th, h = bounds(x, sr); v = e > th; g = []; run = 0
    for i in range(a // h, b // h):
        if not v[i]: run += 1
        else:
            if run * .02 >= .35: g.append(round(run * .02, 2))
            run = 0
    return g
if sys.argv[1] == 'check':
    from faster_whisper import WhisperModel
    import scipy.signal as ss
    m = WhisperModel('small', device='cpu', compute_type='int8')
    res = {}
    for sc, L in T.items():
        for it in L:
            if it[1] == 'KEEP': continue
            key = f'{sc}__{it[0]}'
            for f in sorted(glob.glob(f'{RAW}/{key}_*.wav')):
                x, sr = sf.read(f); y = ss.resample_poly(x, 16000, sr).astype('float32')
                txt = ' '.join(s.text for s in m.transcribe(y, language='en')[0]).strip()
                s = sim(txt, it[2]); g = gaps(x, sr)
                res.setdefault(key, []).append(dict(f=f, txt=txt, sim=round(s, 2), gaps=g))
    choice, bad = {}, []
    for key, R in res.items():
        R.sort(key=lambda r: (-(r['sim'] >= .85 and max(r['gaps'] or [0]) <= .9), -(r['sim'] >= .85), sum(r['gaps']), -r['sim']))
        choice[key] = R[0]
        if R[0]['sim'] < .85 or max(R[0]['gaps'] or [0]) > .9: bad.append(key)
    json.dump(dict(choice=choice, all=res), open(f'{W}/choice.json', 'w'), indent=1)
    for k in bad: print('DA RIFARE', k, choice[k]['sim'], choice[k]['gaps'], '|', choice[k]['txt'])
    print('ok', len(choice), 'battute,', len(bad), 'da rifare'); print('BAD=' + ','.join(bad))
    sys.exit()
# ---------- build ----------
CH = json.load(open(f'{W}/choice.json'))['choice']
def prep(sc, it, dst):
    lab, v = it[0], it[1]
    if v == 'KEEP':
        subprocess.run(['cp', f'{P}/{EPMAP[sc]}/ext/{lab}.wav', dst], check=True); return
    x, sr = sf.read(CH[f'{sc}__{lab}']['f']); a, b, *_ = bounds(x, sr); y = x[a:b].copy()
    f = int(sr * .06); y[-f:] *= np.linspace(1, 0, f)
    sf.write('/tmp/_p.wav', y, sr)
    af = 'anull' if v != 'E' else f'asetrate={sr}*1.25,aresample={sr},atempo=0.88'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/_p.wav', '-af', af, dst], check=True)
def short_audio(sc, sr=24000):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{REPO}/Short_{sc}.mp4', '-vn', '-ac', '1', '-ar', str(sr), '/tmp/_sa.wav'], check=True)
    return sf.read('/tmp/_sa.wav')[0]
def old_scene(sc, out):
    sr = 24000; o = short_audio(sc); bed = o.copy(); L = T[sc]; voices = []
    e, h = env(o, sr); th = .06 * e.max()
    for i, it in enumerate(L):
        lab, v, txt, t0, t1 = it
        i0, i1 = int(t0 * sr), int(t1 * sr)
        on = next((k * h for k in range(i0 // h, min(len(e), i1 // h)) if e[k] > th), i0)
        off = i1
        for k in range(min(len(e) - 1, i1 // h), on // h, -1):
            if e[k] > th: off = (k + 1) * h; break
        a, b = max(0, on - int(.06 * sr)), min(len(o), off + int(.12 * sr))
        g = np.ones(len(o)); fd = int(.05 * sr)
        g[a:b] = .05; g[max(0, a - fd):a] = np.linspace(1, .05, a - max(0, a - fd)); g[b:b + fd] = np.linspace(.05, 1, len(g[b:b + fd]))
        bed *= g
        voices.append([on / sr, lab, v, None])
    for i in range(len(voices)): voices[i][3] = voices[i + 1][0] if i + 1 < len(voices) else len(o) / sr
    mix = bed.copy()
    for (t, lab, v, nxt), it in zip(voices, L):
        prep(sc, it, '/tmp/_v.wav'); s, _ = sf.read('/tmp/_v.wav')
        s = s / (np.abs(s).max() + 1e-6) * .8
        slot = nxt - t - .08
        if len(s) / sr > slot:
            tempo = min(1.35, len(s) / sr / slot); sf.write('/tmp/_v1.wav', s, sr)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/_v1.wav', '-af', f'rubberband=tempo={tempo:.3f}:formant=preserved', '/tmp/_v2.wav'], check=True)
            s, _ = sf.read('/tmp/_v2.wav'); print('  ', sc, lab, 'x%.2f' % tempo)
        i = int(t * sr); mix[i:i + len(s)] += s[:len(mix) - i] * np.abs(o).max() / .95
    sf.write(out, np.clip(mix, -1, 1), sr)
def story_scene(sc, out):
    d = f'{W}/{sc}'; os.makedirs(d, exist_ok=True)
    for it in T[sc]: prep(sc, it, f'{d}/{it[0]}.wav')
    r = subprocess.run(['python3', f'{P}/dubmix.py', f'{P}/{EPMAP[sc]}', d, f'{REPO}/Short_{sc}.mp4', out], capture_output=True, text=True, cwd=P)
    print('  ', sc, r.stdout.strip().split('\n')[-1][-60:], r.stderr.strip()[-200:] if r.returncode else '')
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
parts = []
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{C7}/seg/000.mp4', '-vn', '-ar', '48000', '-ac', '2', f'{W}/a_000.wav'], check=True); parts.append(f'{W}/a_000.wav')
only = sys.argv[2].split(',') if len(sys.argv) > 2 else None
for k, sc in enumerate(ORDER, 1):
    kk = '%02d' % k; raw = f'{W}/raw_{kk}.wav'; fin = f'{W}/a_{kk}.wav'
    if not only or sc in only or not os.path.exists(fin):
        (old_scene if sc in OLD else story_scene)(sc, raw)
        D = dur(f'{C7}/seg/{kk}b.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000', '-ac', '2', '-ar', '48000', fin], check=True)
        y, _ = sf.read(fin); n = int(round(D * 48000)); z = np.zeros((n, 2)); z[:min(n, len(y))] = y[:n]; sf.write(fin, z, 48000, subtype='PCM_16')
    parts.append(fin)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{C7}/seg/999.mp4', '-vn', '-ar', '48000', '-ac', '2', f'{W}/a_999.wav'], check=True); parts.append(f'{W}/a_999.wav')
open(f'{W}/concat.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{W}/concat.txt', '-c:a', 'pcm_s16le', f'{W}/SpecialeNatale_EN.wav'], check=True)
print('TOTALE', dur(f'{W}/SpecialeNatale_EN.wav'), 'video', dur(f'{C7}/RidiRidi_Speciale_Natale.mp4'))
