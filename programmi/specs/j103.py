# Lo spumante: prove per Capodanno -> il tappo vola, papà si fa la doccia di schiuma
# -> Gigi: "dovevi aprirlo, non farci la doccia!" -> "era solo una prova" -> il tappo ricade in testa (BONK)
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1180, 640
def POP(): return m('pop')
def DROP(): return m('P2_end') + .25
def SHAKE(t): return t < POP()
def bottle(x, y, rot, corked):
    c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -32, -40, 64, 150, 22); fs('#2E7D32', 6)
    c.move_to(-32, -20); c.curve_to(-30, -70, -14, -80, -14, -120); c.line_to(14, -120); c.curve_to(14, -80, 30, -70, 32, -20); c.close_path(); fs('#2E7D32', 6)
    rrect(c, -17, -150, 34, 50, 6); fs('#FFC107', 5)
    rrect(c, -26, 10, 52, 46, 6); fs('#FFF8E1', 4)
    text(c, 'BRUT', 0, 42, 18, '#C62828', '#FFF8E1', 0)
    if corked: cork(0, -160, 1.0, 0)
    c.restore()
def cork(x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -16, -36, 32, 40, 10); fs('#D7A86E', 5)
    rrect(c, -20, -6, 40, 14, 5); fs('#8D6E63', 4)
    c.restore()
def foam_face(t):
    def hk(hy):
        if t < POP() + .25: return
        k = ease_out_back(seg(t, POP() + .25, POP() + .7), 1.4)
        if k <= 0: return
        for (fx, fy, r) in ((-60, -75, 34), (10, -90, 38), (75, -70, 30), (-110, 60, 34), (115, 65, 34), (-55, 105, 40), (10, 120, 46), (70, 105, 40), (-15, 165, 34), (40, 168, 28)):
            ellipse(c, fx * k, hy + fy, r * k + .1, r * .85 * k + .1); c.set_source_rgba(1, 1, 1, .97); c.fill_preserve()
            c.set_source_rgba(*hexc('#B0BEC5'), .9); c.set_line_width(3); c.stroke()
        # gocce che colano
        for j, fx in enumerate((-80, -20, 50, 95)):
            d = ((t - POP() - .6) * 60 + j * 23) % 120
            if t > POP() + .6:
                ellipse(c, fx, hy + 150 + d, 9, 13); c.set_source_rgba(1, 1, 1, .9 * (1 - d / 120)); c.fill()
        for (fx, fy) in ((-40, -80), (70, 110), (0, 125)):
            ellipse(c, fx * k, hy + fy, 10 * k + .1, 8 * k + .1); c.set_source_rgba(.85, .95, 1, .9); c.fill()
        if t >= DROP() + .45:
            kk = ease_out_back(seg(t, DROP() + .45, DROP() + .75), 1.8)
            ellipse(c, 10, hy - 175, 52 * kk + .1, 40 * kk + .1); fs('#EF5350', 6)
    return hk
CUR = [None]
def back(t, G, A):
    xmas_tree(560)
    A['st']['outfit'] = dict(hat=foam_face(t))
    CUR[0] = A
def props_(t, G, A):
    del HAND_LOG[:]
    ph = hand(PH, 'L')
    S = A['S']; hx, hy = head_of('papa', A['x'], S)
    if ph:
        bx, by = ph[0], ph[1] - 40
        rot = -.35 if t >= POP() else -.15 + .12 * math.sin(t * 22)
        bottle(bx, by, rot, t < POP())
        top = (bx + 150 * math.sin(rot) * -1 * -1 + 0, by - 150)
        top = (bx + 160 * math.sin(rot), by - 160 * math.cos(rot))
        # getto di schiuma dalla bottiglia verso la faccia
        if POP() <= t < POP() + 1.0:
            for j in range(14):
                u = ((t - POP()) * 3 + j / 14) % 1
                fx = top[0] + (hx - top[0]) * u + 20 * math.sin(j * 1.7 + t * 9)
                fy = top[1] + (hy + 40 - top[1]) * u - 120 * math.sin(math.pi * u)
                ellipse(c, fx, fy, 22 + 14 * u, 20 + 12 * u); c.set_source_rgba(1, 1, 1, .92); c.fill()
        # bollicine che salgono dalla bottiglia
        if t >= POP() + 1.0:
            for j in range(4):
                u = (t * .8 + j / 4) % 1
                ellipse(c, top[0] + 10 * math.sin(j + t * 4), top[1] - u * 90, 8, 8); c.set_source_rgba(1, 1, 1, .8 * (1 - u)); c.fill()
    if POP() <= t < POP() + .6:
        k = ease_out_back(seg(t, POP(), POP() + .2), 1.7)
        text(c, 'POP!', 860, 300, 110 * k + 1, '#FFFFFF', '#2E7D32', 9)
    # il tappo vola su
    if POP() <= t < POP() + .5 and ph:
        u = seg(t, POP(), POP() + .5)
        cork(ph[0] - 40 + 80 * u, ph[1] - 200 - 900 * u, 1.3, t * 20)
    # il tappo ricade in testa
    if t >= DROP():
        u = seg(t, DROP(), DROP() + .45)
        y = -80 + (hy - 230 * S + 80) * u * u
        if u < 1:
            cork(hx + 10, y, 1.3, t * 18)
        else:
            v = t - DROP() - .45; x = hx + 10 + 260 * v; y2 = hy - 230 * S - 250 * v + 900 * v * v
            if y2 < FL - 30: cork(x, y2, 1.3, v * 12)
            else: cork(x, FL - 30, 1.3, 1.57)
            if t < DROP() + 1.9:
                for j in range(3):
                    a = t * 7 + j * 2.1
                    sticker(c, '⭐', hx + 140 * math.cos(a), hy - 210 * S + 40 * math.sin(a), 44)
            if t < DROP() + 1.2:
                text(c, 'BONK!', hx - 160, hy - 250 * S, 90 * ease_out_back(seg(t, DROP() + .45, DROP() + .7), 1.6) + 1, '#FFFFFF', '#E53935', 8)
def arm_shake(t):
    dy = 35 * math.sin(t * 22) if SHAKE(t) else 0
    return ((-150, Y - 540 + dy * .4), (-180, Y - 650 + dy), -1.6, 'open', -1, .6, .1)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['jy'] = 6 * abs(math.sin(t * 11))
    A['st']['lean'] = .04 * math.sin(t * 11)
    A['st'].update(look=-.9, smile=1, lid=.1, brows=BROWS['raised'], armL=arm_shake(t), armR=ADULT['proud']['R'])
    G['st'].update(look=.9, smile=.5, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
    G['jy'] = 6 * abs(math.sin(t * 6))
def p_pop(G, A, t):
    u = seg(t, POP(), POP() + .35)
    A['jy'] = 30 * math.sin(math.pi * u)
    A['st']['lean'] = .12 * math.sin(math.pi * seg(t, POP() + .2, POP() + .9))
    A['st'].update(look=-.9, smile=-.5, lid=0, brows=BROWS['shock'], shockface=t < POP() + 1.4, armL=((-150, Y - 540), (-200, Y - 640), -1.9, 'open', -1, .6, .1), armR=ADULT['shock']['R'])
    G['jy'] = 30 * math.sin(math.pi * seg(t, POP() + .05, POP() + .45))
    G['st'].update(shockface=t < POP() + .7, look=.9, armL=G2['shock']['L'], armR=G2['shock']['R'])
    if t > POP() + .9:
        G['st'].update(shockface=False, laugh=1, smile=1, lid=.6, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
        G['jy'] = 12 * abs(math.sin(t * 9))
def p_g1(G, A, t):
    A['jy'] = 0; A['st']['lean'] = .02 * math.sin(t * 3)
    A['st'].update(shockface=False, look=-.9, smile=-.4, lid=.3, brows=BROWS['worried'] if 'worried' in BROWS else BROWS['puzzled'], armR=ADULT['rest']['R'])
    G['jy'] = 6 * abs(math.sin(t * 7))
    G['st'].update(laugh=0, shockface=False, look=.9, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
def p_p2(G, A, t):
    A['st'].update(look=-.7, smile=.4, lid=.4, brows=BROWS['raised'], armR=ADULT['explain']['R'] if 'explain' in ADULT else ADULT['proud']['R'])
    A['st']['lean'] = -.04
    G['jy'] = 0
    G['st'].update(smile=.6, lid=.3, brows=BROWS['puzzled'], armR=G2['rest']['R'])
    if t >= DROP() + .45:
        A['jy'] = -26 * math.sin(math.pi * seg(t, DROP() + .45, DROP() + .75))
        dk = math.exp(-(t - DROP() - .45) * 1.6)
        A['st']['lean'] = .1 * math.sin((t - DROP()) * 9) * dk
        A['st'].update(shockface=t < DROP() + 1.0, smile=-.6, lid=.6, brows=BROWS['worried'] if 'worried' in BROWS else BROWS['puzzled'], armR=ADULT['rest']['R'])
        G['st'].update(laugh=1 if t > DROP() + .7 else 0, smile=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
        if t > DROP() + .7: G['jy'] = 14 * abs(math.sin(t * 9))
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'G1', 'P2'], spk=['papa', 'gigi', 'papa'], punch='G1', props=props_,
            poses=[('j103_in', p_in), ('pop', p_pop), ('G1', p_g1), ('P2', p_p2)],
            cam=[('j103_in', (1.1, 1050, 500)), (lambda: m('pop') - .05, (1.2, 1150, 460)), (lambda: m('G1') - .05, (1.0, 930, 540)),
                 (lambda: m('P2') - .05, (1.15, 1120, 480)), (lambda: m('P2_end') + .2, (1.0, 1000, 540))],
            burst=(880, 290, 'CHE DOCCIA!', '#2E7D32'))
SEQ = [('mark','j103'),('mark','j103_in'),('pause',0.3),
 ('line','papa',"Prove per Capodanno! Guardate come si stappa lo spumante!",'P1'),('pause',0.25),('mark','pop'),('pause',1.7),
 ('line','gigi',"Papà, lo spumante dovevi aprirlo... non farci la doccia!",'G1'),('sfx','rimshot',0.2),('pause',0.6),
 ('line','papa',"Era solo... una prova!",'P2'),('pause',2.6),('mark','j103_end'),('pause',1.0)]
