# Il vischio: papà aspetta il bacio della mamma sotto il vischio -> arriva la nonna (SMACK, rossetto)
# -> Gigi: "il bacio è arrivato... ma dalla nonna!" -> fuori campo la mamma: "E quel rossetto?!" -> ciabatta
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX, NX = 1080, 620, 1390
def NON(): return m('nonna')
def SMACK(): return m('smack')
def FLY(): return m('M1_end') + .05
def HIT(): return FLY() + .55
def nonna_extras(hy):
    # crocchia grigia + occhiali tondi + rossetto
    ellipse(c, 0, hy - 190, 70, 58); fs('#CFD8DC', 7)
    c.move_to(-60, hy - 200); c.curve_to(-20, hy - 230, 20, hy - 230, 60, hy - 200); c.set_source_rgba(*hexc('#90A4AE'), .9); c.set_line_width(5); c.stroke()
    for sd in (-1, 1):
        ellipse(c, sd * 60, hy + 8, 50, 48); c.set_source_rgba(.85, .95, 1, .25); c.fill_preserve(); c.set_source_rgb(*hexc('#6D4C41')); c.set_line_width(8); c.stroke()
    c.move_to(-10, hy + 4); c.line_to(10, hy + 4); c.set_line_width(7); c.stroke()
    for sd in (-1, 1): ellipse(c, sd * 98, hy + 82, 24, 14); c.set_source_rgba(*hexc('#FF7FA8'), .55); c.fill()
NONNA = dict(shirt='#9575CD', shade='#7E57C2', plaid=None, pocket=None, pants='#5D4037', shoes='#3E2723', hair='#B0BEC5', hair_hi='#ECEFF1', stache=False, hat=nonna_extras)
def nonna2(c_, x, st, S):
    return papa2(c_, x, dict(st, outfit=NONNA, _key='nonna'), S)
DRAW['nonna'] = nonna2; LIBS['nonna'] = P2
def vischio(t):
    x, y = AX - 175, 420
    c.move_to(x, 0); c.line_to(x, y - 40); c.set_source_rgb(*hexc('#C62828')); c.set_line_width(5); c.stroke()
    rrect(c, x - 26, y - 50, 52, 26, 8); fs('#E53935', 4)
    for k, a in enumerate((-.9, -.3, .3, .9)):
        c.save(); c.translate(x, y - 20); c.rotate(a + .05 * math.sin(t * 2))
        ellipse(c, 0, 46, 18, 44); fs('#66BB6A', 4); c.restore()
    for dx in (-14, 0, 14): ellipse(c, x + dx, y + 10, 11, 11); fs('#FFFFFF', 3)
def lips(x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-40, 0); c.curve_to(-25, -22, -8, -16, 0, -8); c.curve_to(8, -16, 25, -22, 40, 0); c.curve_to(25, 22, -25, 22, -40, 0); c.close_path()
    c.set_source_rgb(*hexc('#E53935')); c.fill()
    c.move_to(-34, 0); c.curve_to(-15, 4, 15, 4, 34, 0); c.set_source_rgb(*hexc('#B71C1C')); c.set_line_width(4); c.stroke()
    c.restore()
def ciabatta(x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ellipse(c, 0, 0, 38, 88); fs('#F06292', 6)
    ellipse(c, 0, 8, 26, 70); fs('#F8BBD0', 3)
    c.move_to(-36, -30); c.curve_to(-40, 20, 40, 20, 36, -30); c.curve_to(30, -60, -30, -60, -36, -30); c.close_path(); fs('#EC407A', 5)
    c.restore()
def back(t, G, A):
    vischio(t)
    if t >= NON():
        u = ease_io(seg(t, NON(), NON() + .9))
        st = dict(A['st']); st['talk'] = SM.get('mamma', 0) if m('N1') <= t < m('N1_end') else 0; st['outfit'] = None
        for k in ('shockface', 'laugh', 'closed'): st[k] = False
        lean = 0.0
        if SMACK() - .25 <= t < SMACK() + .45: lean = -.12 * math.sin(math.pi * seg(t, SMACK() - .25, SMACK() + .45))
        st.update(look=-.9, lid=.4 if SMACK() - .2 <= t < SMACK() + .3 else 0, smile=1, brows=BROWS['raised'], lean=lean,
                  armL=ADULT['shrug']['L'] if t < SMACK() + .5 else ADULT['rest']['L'], armR=ADULT['shrug']['R'] if t < SMACK() + .5 else ADULT['rest']['R'])
        ND = dict(x=2300 - (2300 - NX) * u, S=.74, jy=0, st=st)
        shadow(ND['x'], .74); draw_people(t, [('nonna', ND, ('armL', 'armR'), None)], [])
def props_(t, G, A):
    del HAND_LOG[:]
    S = A['S']; hx, hy = head_of('papa', A['x'], S)
    if t < SMACK():
        # cuoricini mentre papà aspetta il bacio
        for k in range(3):
            ph = (t * .6 + k / 3) % 1
            sticker(c, '❤️', hx - 120 + 60 * k, hy - 160 * S - ph * 160, 34 + 10 * ph)
    if SMACK() <= t:
        k = ease_out_back(seg(t, SMACK(), SMACK() + .25), 1.7)
        lips(hx + 75 * S, hy + 40 * S, .9 * k + .01, -.3)
        if t < SMACK() + .8:
            text(c, 'SMACK!', hx + 230, hy - 180 * S, 100 * k + 1, '#FFFFFF', '#E53935', 9)
    if t >= FLY():
        if t < HIT():
            u = seg(t, FLY(), HIT()); tx, ty = hx + 10, hy - 110 * S
            x = 1700 + (tx - 1700) * u; y = 300 + (ty - 300) * u - 180 * math.sin(math.pi * u)
            for kk in range(3):
                c.move_to(x + 60 + kk * 30, y - 20 + kk * 22); c.line_to(x + 140 + kk * 30, y - 30 + kk * 22); c.set_source_rgba(.3, .3, .3, .5); c.set_line_width(5); c.stroke()
            ciabatta(x, y, 1.2, -t * 14)
        else:
            v = t - HIT(); x = hx + 10 + 320 * v; y = hy - 110 * S - 300 * v + 900 * v * v
            if y > FL - 30: y = FL - 30
            ciabatta(x, y, 1.2, (v * 9) if y < FL - 30 else 1.57)
            kk = ease_out_back(seg(t, HIT(), HIT() + .3), 1.8)
            ellipse(c, hx + 6, hy - 122 * S, 46 * kk, 34 * kk); fs('#EF5350', 5)
            if t < HIT() + 1.4:
                for j in range(3):
                    a = t * 7 + j * 2.1
                    sticker(c, '⭐', hx + 140 * math.cos(a), hy - 200 * S + 40 * math.sin(a), 44)
            if t < HIT() + .8:
                text(c, 'BONK!', hx - 140, hy - 230 * S, 90 * ease_out_back(seg(t, HIT(), HIT() + .25), 1.6) + 1, '#FFFFFF', '#E53935', 8)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['jy'] = 14
    A['st'].update(look=.6, smile=.6, lid=1, brows=BROWS['raised'], armL=ADULT['shrug']['L'], armR=ADULT['shrug']['R'])
    G['st'].update(look=.9, smile=.3, brows=BROWS['puzzled'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_non(G, A, t):
    G['st'].update(look=.9, smile=.9, lid=.1, brows=BROWS['raised'], armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
def p_smack(G, A, t):
    A['jy'] = 0
    A['st'].update(lid=0, look=.9, smile=-.4, brows=BROWS['shock'], shockface=t < SMACK() + 1.0, armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    G['st'].update(shockface=t < SMACK() + .6, armL=G2['shock']['L'], armR=G2['shock']['R'])
def p_g1(G, A, t):
    A['st'].update(shockface=False, look=-.9, smile=-.2, brows=BROWS['worried'] if 'worried' in BROWS else BROWS['puzzled'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['st'].update(shockface=False, look=.9, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
def p_m1(G, A, t):
    A['st'].update(look=.9, smile=-.5, brows=BROWS['shock'], shockface=True, armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    G['st'].update(look=1, smile=-.2, brows=BROWS['shock'], shockface=True, armL=G2['shock']['L'], armR=G2['shock']['R'])
    if t >= HIT():
        A['jy'] = -24 * math.sin(math.pi * seg(t, HIT(), HIT() + .3))
        A['st'].update(shockface=t < HIT() + .6, smile=-.6, lid=.6, brows=BROWS['worried'] if 'worried' in BROWS else BROWS['puzzled'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
        G['st'].update(shockface=False, smile=1, lid=.2, laugh=1 if t > HIT() + .5 else 0, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'N1', 'G1', 'M1'], spk=['papa', 'mamma', 'gigi', 'mamma'], punch='M1', props=props_,
            poses=[('j102_in', p_in), ('nonna', p_non), ('smack', p_smack), ('G1', p_g1), ('M1', p_m1)],
            cam=[('j102_in', (1.15, 1060, 480)), (lambda: m('nonna') - .05, (1.0, 1150, 540)), (lambda: m('smack') - .05, (1.2, 1200, 480)),
                 (lambda: m('G1') - .05, (1.0, 950, 540)), (lambda: m('M1') - .05, (1.0, 1000, 540)), (lambda: m('M1_end') + .06, (1.0, 1000, 540))],
            burst=(880, 290, 'BECCATO!', '#E53935'))
SEQ = [('mark','j102'),('mark','j102_in'),('pause',0.3),
 ('line','papa',"Amore... sono sotto il vischio! Aspetto il mio bacio di Natale!",'P1'),('pause',0.2),('mark','nonna'),('pause',0.5),
 ('line','mamma',"Ma che bel genero! Vieni qua dalla nonna!",'N1'),('pause',0.1),('mark','smack'),('sfx','boing',0.0),('pause',1.1),
 ('line','gigi',"Papà, il bacio è arrivato... ma dalla nonna!",'G1'),('pause',0.3),
 ('line','mamma',"E quel rossetto?!",'M1'),('sfx','whistle',0.1),('sfx','slam',0.62),('pause',2.4),('mark','j102_end'),('pause',1.1)]
