import os, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m=ChatterboxMultilingualTTS.from_pretrained(device='cpu')
V='/home/claude/peratoons/voci_vids/'
L=[('aw2_G1','G',"Papà, la macchina brilla... ma tu hai fatto anche lo sciampo!",0.8,0.35),
 ('aw2_P3','P',"Oh nooo! Il finestrino aperto!",0.95,0.3),
 ('aw3_P3','P',"Oh no! Il finestrino aperto!!",1.0,0.25)]
R={'G':V+'gigi_ref.wav','P':V+'papa_ref.wav','M':V+'mamma_ref.wav'}
for i in range(5):
  for k,s,t,ex,cf in L:
    out=f'{k}_{i}.wav'
    if os.path.exists(out): continue
    w=m.generate(t,language_id='it',audio_prompt_path=R[s],exaggeration=ex,cfg_weight=cf); ta.save(out,w,m.sr); print('ok',k,i,flush=True)
