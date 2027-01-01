import os, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m=ChatterboxMultilingualTTS.from_pretrained(device='cpu')
V='/home/claude/peratoons/voci_vids/'
L=[('bc_P2','P',"Ti ho lasciato da dieci minuti... sto correndo e basta!",0.95,0.3),('bc_G3','G',"Ciao papà! Ci vediamo a casa!",0.95,0.3)]
R={'G':V+'gigi_ref.wav','P':V+'papa_ref.wav'}
for i in range(3,6):
  for k,s,t,ex,cf in L:
    out=f'{k}_{i}.wav'
    if os.path.exists(out): continue
    w=m.generate(t,language_id='it',audio_prompt_path=R[s],exaggeration=ex,cfg_weight=cf); ta.save(out,w,m.sr); print('ok',k,i,flush=True)
