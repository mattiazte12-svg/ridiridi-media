# I buoni propositi: "palestra tutti i giorni!" "come l'anno scorso?" "esatto!" "allora zero giorni!"
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1180, 640
HOLD_UP = ((-150, Y - 560), (-170, Y - 700), -1.7, 'open', -1, .6, .1)
def calendar():
    x, y = 790, 250
    rrect(c, x - 110, y - 130, 220, 250, 10); fs('#FFFFFF', 6)
    c.rectangle(x - 110, y - 130, 220, 60); c.set_source_rgb(*hexc('#E53935')); c.fill()
    text(c, '2026', x, y - 88, 44, '#FFFFFF', '#E53935', 0)
    for r in range(4):
        for k in range(5):
            cx = x - 85 + k * 42; cy = y - 40 + r * 40
            ellipse(c, cx, cy, 9, 9); c.set_source_rgb(*hexc('#B0BEC5')); c.fill()
    text(c, 'PALESTRA: ZERO', x, y + 160, 30, '#E53935', '#FFFFFF', 0)
def dumbbell(x, y, k=1.0):
    c.rectangle(x - 40 * k, y - 6, 80 * k, 12); c.set_source_rgb(*hexc('#90A4AE')); c.fill()
    for d in (-1, 1): rrect(c, x + d * 45 * k - 12, y - 26, 24, 52, 6); fs('#37474F', 4)
def back(t, G, A):
    xmas_tree(560)
    calendar()
def props_(t, G, A):
    del HAND_LOG[:]
    ph = hand(PH, 'L')
    if ph and t < m('G2_end') + .2:
        dumbbell(ph[0], ph[1] - 10)
    elif ph:
        u = seg(t, m('G2_end') + .2, m('G2_end') + .6)
        dumbbell(ph[0] + 20, ph[1] + 250 * u * u)
        if u >= 1 and t < m('G2_end') + 1.3:
            text(c, 'BONK!', A['x'] - 120, 900, 70, '#FFFFFF', '#37474F', 7)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.9, smile=1, brows=BROWS['raised'], armL=HOLD_UP, armR=ADULT['proud']['R'])
    G['st'].update(look=.9, smile=.3, brows=BROWS['puzzled'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_g1(G, A, t):
    G['st'].update(smile=.4, brows=BROWS['puzzled'], armR=G2['explain']['R'])
def p_p2(G, A, t):
    A['st'].update(smile=1, lid=.2, brows=BROWS['raised'])
    G['st'].update(armR=G2['rest']['R'])
def p_g2(G, A, t):
    G['st'].update(smile=1, lid=.2, brows=BROWS['raised'], armR=G2['explain']['R'])
    if t >= m('G2_end') + .2:
        A['st'].update(armL=ADULT['rest']['L'], smile=-.3, brows=BROWS['worried'] if 'worried' in BROWS else BROWS['puzzled'], shockface=t >= m('G2_end') + .6)
    else:
        A['st'].update(smile=-.2, brows=BROWS['puzzled'])
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'G1', 'P2', 'G2'], spk=['papa', 'gigi', 'papa', 'gigi'], punch='G2', props=props_,
            poses=[('j101_in', p_in), ('G1', p_g1), ('P2', p_p2), ('G2', p_g2)],
            cam=[('j101_in', (1.0, 960, 540)), (lambda: m('G2') - .05, (1.0, 1000, 540))],
            burst=(880, 290, 'ZERO GIORNI!', '#37474F'))
SEQ = [('mark','j101'),('mark','j101_in'),('pause',0.4),
 ('line','papa',"Quest'anno vado in palestra tutti i giorni!",'P1'),('pause',0.25),
 ('line','gigi',"Come l'anno scorso?",'G1'),('pause',0.2),
 ('line','papa',"Esatto!",'P2'),('pause',0.3),
 ('line','gigi',"Allora anche quest'anno: zero giorni!",'G2'),('sfx','rimshot',0.25),('pause',2.2),('mark','j101_end'),('pause',1.1)]
