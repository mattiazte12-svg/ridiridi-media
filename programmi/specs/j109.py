# La bilancia dopo le feste: "UNA PERSONA ALLA VOLTA!" -> "ci sono solo io!" -> Gigi: "conta anche il panettone!"
# -> la bilancia si rompe: la molla salta fuori e papà fa un salto
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1150, 640
SCX = 1150
def STEP(): return m('step')
def BRK(): return m('G1_end') + .3
def scale_draw(t):
    c.save(); c.translate(SCX, FL - 6)
    rrect(c, -150, -34, 300, 40, 14); fs('#ECEFF1', 6)
    rrect(c, -60, -28, 120, 26, 6); fs('#263238', 3)
    if t >= STEP():
        txt = '%03d' % (int(t * 37) % 1000) if t < STEP() + .7 else ('ERR' if t >= BRK() else '???')
        text(c, txt, 0, -7, 22, '#76FF03', '#263238', 0)
    c.restore()
def banner(t):
    if not (STEP() + .7 <= t < BRK()): return
    k = ease_out_back(seg(t, STEP() + .7, STEP() + 1.0), 1.6)
    c.save(); c.translate(870, 150); c.scale(.8 * k + .01, .8 * k + .01); c.rotate(-.05)
    rrect(c, -230, -70, 460, 140, 24); fs('#263238', 7)
    text(c, 'UNA PERSONA', 0, -12, 52, '#76FF03', '#263238', 0)
    text(c, 'ALLA VOLTA!', 0, 46, 52, '#76FF03', '#263238', 0)
    c.restore()
def spring(t, hx, hy):
    if t < BRK(): return
    u = seg(t, BRK(), BRK() + .9)
    x = SCX + 260 * u; y = FL - 40 - 700 * u + 900 * u * u
    c.save(); c.translate(x, y); c.rotate(t * 12)
    for k in range(6):
        c.move_to(-26, -30 + k * 12); c.line_to(26, -24 + k * 12)
    c.set_source_rgb(*hexc('#90A4AE')); c.set_line_width(8); c.stroke(); c.restore()
def back(t, G, A):
    xmas_tree(400)
    scale_draw(t)
def props_(t, G, A):
    del HAND_LOG[:]
    S = A['S']; hx, hy = head_of('papa', A['x'], S, A.get('jy', 0))
    banner(t)
    if STEP() <= t < STEP() + .5:
        text(c, 'BIP!', SCX + 230, FL - 120, 60, '#FFFFFF', '#263238', 6)
    spring(t, hx, hy)
    if BRK() <= t < BRK() + .8:
        text(c, 'BOING!', SCX - 300, FL - 300, 90 * ease_out_back(seg(t, BRK(), BRK() + .25), 1.6) + 1, '#FFFFFF', '#E53935', 9)
def p_in(G, A, t):
    A['x'] = AX - 260 + 260 * ease_io(seg(t, .2, 1.4)); G['x'] = GX
    A['jy'] = 0; A['st']['lean'] = 0
    A['st'].update(look=.9, smile=.6, lid=.2, brows=BROWS['raised'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    stride(A, 'papa', t, .2, 1.4, 1, speed=10, amp=.7)
    G['st'].update(look=.9, smile=.6, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
    if t > 1.4: A['st'].update(look=-.9, smile=.8, armL=ADULT['proud']['L'] if 'proud' in ADULT else ADULT['rest']['L'], armR=ADULT['proud']['R'])
def p_step(G, A, t):
    A['x'] = AX
    u = seg(t, STEP(), STEP() + .35)
    A['jy'] = 26 * ease_io(u) + 30 * math.sin(math.pi * u)
    A['st'].update(walk=0, walkamp=0, turn=0, look=-.2, smile=.8, lid=.1, brows=BROWS['raised'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    if t > STEP() + .7:
        A['st'].update(shockface=t < STEP() + 1.4, smile=-.5, brows=BROWS['shock'], armL=ADULT['shock']['L'], armR=ADULT['shock']['R'], look=-.4)
    G['st'].update(look=.9, smile=.8, brows=BROWS['raised'])
def p_p2(G, A, t):
    A['jy'] = 26; A['st'].update(shockface=False, look=-.9, smile=-.6, brows=BROWS['angry'], armL=ADULT['shrug']['L'], armR=ADULT['shrug']['R'])
    A['st']['lean'] = .03 * math.sin(t * 8)
    G['jy'] = 0; G['st'].update(look=.9, smile=.5, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_g1(G, A, t):
    A['jy'] = 26; A['st']['lean'] = 0
    A['st'].update(look=-.9, smile=-.4, lid=.3, brows=BROWS['worried'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['jy'] = 6 * abs(math.sin(t * 7))
    G['st'].update(look=.9, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
    if t >= BRK():
        u = seg(t, BRK(), BRK() + .6)
        A['jy'] = 26 * (1 - u) + 160 * math.sin(math.pi * u)
        A['st'].update(shockface=t < BRK() + 1.0, smile=-.6, brows=BROWS['shock'], armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
        A['st']['lean'] = .12 * math.sin((t - BRK()) * 9) * math.exp(-(t - BRK()) * 1.5)
        G['st'].update(laugh=1 if t > BRK() + .4 else 0, smile=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
        if t > BRK() + .4: G['jy'] = 14 * abs(math.sin(t * 9))
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'P2', 'G1'], spk=['papa', 'papa', 'gigi'], punch='G1', props=props_,
            poses=[('j109_in', p_in), ('step', p_step), ('P2', p_p2), ('G1', p_g1)],
            cam=[('j109_in', (.8, 1050, 560)), (lambda: m('P1') - .05, (.8, 1080, 560)), (lambda: m('step') - .05, (.78, 1120, 560)),
                 (lambda: m('P2') - .05, (.85, 1120, 560)), (lambda: m('G1') - .05, (.75, 900, 560)), (lambda: m('G1_end') + .1, (.75, 960, 540))],
            burst=(880, 290, 'COL PANETTONE!', '#2E7D32'))
SEQ = [('mark','j109'),('mark','j109_in'),('pause',0.3),
 ('line','papa',"Dopo le feste... vediamo quanto peso!",'P1'),('pause',0.2),('mark','step'),('pause',2.0),
 ('line','papa',"Ma come, una persona alla volta? Ci sono solo io!",'P2'),('pause',0.3),
 ('line','gigi',"Papà, la bilancia conta anche il panettone che hai mangiato!",'G1'),('pause',2.8),('mark','j109_end'),('pause',1.0)]
