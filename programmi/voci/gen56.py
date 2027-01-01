import os, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m=ChatterboxMultilingualTTS.from_pretrained(device='cpu')
V='/home/claude/peratoons/voci_vids/'
L=[('aw_P1','P',"Autolavaggio! La macchina tornerà come nuova!",0.85,0.35),
 ('aw_P2','P',"Perfetta! Pulitissima!",0.85,0.35),
 ('aw_G1','G',"Papà, la macchina brilla... ma tu hai fatto anche lo shampoo!",0.8,0.35),
 ('aw_P3','P',"Nooo! Il finestrino aperto!",0.95,0.3)]
R={'G':V+'gigi_ref.wav','P':V+'papa_ref.wav','M':V+'mamma_ref.wav'}
for i in range(4):
  for k,s,t,ex,cf in L:
    out=f'{k}_{i}.wav'
    if os.path.exists(out): continue
    w=m.generate(t,language_id='it',audio_prompt_path=R[s],exaggeration=ex,cfg_weight=cf); ta.save(out,w,m.sr); print('ok',k,i,flush=True)
