import os, sys
sys.path.insert(0,'/home/claude/peratoons/dub_en'); from lines_c7 import T
import torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m=ChatterboxMultilingualTTS.from_pretrained(device='cpu')
V='/home/claude/peratoons/voci_vids/'
R={'B':V+'babbo_ref.wav','G':V+'gigi_ref.wav','P':V+'papa_ref.wav','M':V+'mamma_ref.wav','E':V+'gigi_ref.wav'}
EX={'G':0.6,'P':0.55,'B':0.75,'M':0.6,'E':0.65}
D='/home/claude/peratoons/dub_en/raw'; os.makedirs(D,exist_ok=True)
takes=int(sys.argv[1]) if len(sys.argv)>1 else 1
only=sys.argv[2].split(',') if len(sys.argv)>2 else None
for i in range(takes):
  for sc,L in T.items():
    for it in L:
      lab,v,txt=it[0],it[1],it[2]
      if v=='KEEP': continue
      key=f'{sc}__{lab}'
      if only and key not in only: continue
      out=f'{D}/{key}_{i}.wav'
      if os.path.exists(out): continue
      w=m.generate(txt,language_id='en',audio_prompt_path=R[v],exaggeration=EX[v],cfg_weight=0.5)
      ta.save(out,w,m.sr); print('ok',key,i,flush=True)
