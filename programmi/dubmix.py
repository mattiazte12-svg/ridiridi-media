"""Traccia doppiata: python3 dubmix.py EP EN_EXT_DIR VIDEO_ORIG OUT.wav
Usa i tempi della versione italiana (EP/story.py), mette le battute inglesi (EN_EXT_DIR/LABEL.wav) agli stessi
istanti, accelera solo se una battuta sfora lo spazio, ricostruisce musica/effetti e aggiunge gli effetti extra
che erano stati mixati nel video finale (residuo video - mix italiano)."""
import sys, os, subprocess, numpy as np, soundfile as sf
EP, END, VID, OUTW = sys.argv[1:5]
sys.argv = ['pilot_audio.py', EP]
src = open('/home/claude/peratoons/pilot_audio.py').read().split("if __name__ == '__main__':")[0]
exec(src)
exec(open(f'{EP}/story.py').read())
total, marks, voice_it, fx, lines = build_story(SEQ)
labs = [l['label'] for l in lines]
starts = [marks[l] for l in labs]
voice = []
for i, lab in enumerate(labs):
    f = os.path.join(END, lab + '.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f, '-af', 'highpass=f=80,acompressor=threshold=-20dB:ratio=2:attack=10:release=150:makeup=1.5', '-ac', '1', '-ar', str(SR), '/tmp/_d.wav'], check=True)
    s, _ = sf.read('/tmp/_d.wav'); s = np.asarray(s, np.float32)
    ii = np.where(np.abs(s) > .01)[0]; s = s[max(0, ii[0] - 600): ii[-1] + 1800]; s = s / (np.abs(s).max() + 1e-6) * .85
    slot = (starts[i + 1] if i + 1 < len(starts) else total) - starts[i] - .08
    if len(s) / SR > slot:
        tempo = min(1.35, (len(s) / SR) / slot)
        sf.write('/tmp/_d1.wav', s, SR)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/_d1.wav', '-af', f'rubberband=tempo={tempo:.3f}:formant=preserved', '/tmp/_d2.wav'], check=True)
        s, _ = sf.read('/tmp/_d2.wav'); s = np.asarray(s, np.float32); print(lab, 'accelerata x%.2f' % tempo)
    voice.append((starts[i], s, lines[i]['spk']))
mix = mixdown(total, voice, fx)
mit = mixdown(total, voice_it, fx)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', VID, '-vn', '-ac', '1', '-ar', str(SR), '/tmp/_dv.wav'], check=True)
v, _ = sf.read('/tmp/_dv.wav')
k = min(len(v), len(mit)); g = np.dot(v[:k], mit[:k]) / np.dot(mit[:k], mit[:k])
res = v[:k] - g * mit[:k]
out = np.zeros(len(v)); kk = min(k, len(mix)); out[:kk] = g * mix[:kk]; out[:k] += res
sf.write(OUTW, np.clip(out, -1, 1), SR)
print('ok', OUTW, 'gain %.3f' % g, 'residuo rms %.4f' % float(np.sqrt(np.mean(res ** 2))))
