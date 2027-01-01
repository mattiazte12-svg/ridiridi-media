import os, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m=ChatterboxMultilingualTTS.from_pretrained(device='cpu')
V='/home/claude/peratoons/voci_vids/'
L=[('nt_P1','P',"Pronto, mamma? Ti metto in vivavoce!",0.8,0.35),
 ('nt_N1','M',"Ciao tesoro! Hai mangiato?!",0.95,0.3),
 ('nt_N2','M',"E copriti bene, che fa freddo!",0.95,0.3),
 ('nt_G1','G',"Papà, il telefono non serve... la sentiamo da casa sua!",0.8,0.35),
 ('nt_N3','M',"Ti ho sentito, Gigi!",0.95,0.3)]
R={'G':V+'gigi_ref.wav','P':V+'papa_ref.wav','M':V+'mamma_ref.wav'}
for i in range(4):
  for k,s,t,ex,cf in L:
    out=f'{k}_{i}.wav'
    if os.path.exists(out): continue
    w=m.generate(t,language_id='it',audio_prompt_path=R[s],exaggeration=ex,cfg_weight=cf); ta.save(out,w,m.sr); print('ok',k,i,flush=True)
