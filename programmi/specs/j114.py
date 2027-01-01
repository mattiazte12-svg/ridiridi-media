# La spesa: "Vado al supermercato, compro solo il latte!" -> POCO DOPO papà torna con un carrello strapieno
# -> Gigi: "Papà... e il latte?" -> "Nooo! Il latte! L'ho dimenticato!" -> il carrello si ribalta, un'arancia in testa a papà
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1180, 420
COAT = dict(shirt='#6D4C41', shade='#4E342E', plaid=None, pocket='#5D4037', coat='#5D4037', sleeve=1.0)
def OUT0(): return m('P1_end') + .1
def OUT1(): return OUT0() + 1.3
def CARD(): return m('card')
def BACK(): return m('back')
def IN1(): return BACK() + 1.6
def TIP(): return m('P2_end') + .3
def HIT(): return TIP() + .9
def papa_x(t):
    if t < OUT0(): return AX
    if t < OUT1(): return AX + 820 * ease_io(seg(t, OUT0(), OUT1()))
    if t < BACK(): return 2100
    if t < IN1(): return 2100 - (2100 - AX) * ease_io(seg(t, BACK(), IN1()))
    return AX
ITEMS = [('#1E88E5', 0, 0, 90, 60, 'PASTA'), ('#FDD835', 70, -10, 60, 90, ''), ('#E53935', -70, -20, 70, 70, 'BISCOTTI'),
         ('#43A047', 20, -90, 100, 56, 'VERDURA'), ('#FB8C00', -50, -110, 60, 60, ''), ('#8E24AA', 60, -130, 70, 80, 'CEREALI'),
         ('#D4A056', -20, -200, 110, 70, 'PANETTONE'), ('#EC407A', 50, -270, 60, 60, ''), ('#00ACC1', -40, -290, 70, 60, 'DETERSIVO'),
         ('#FFEB3B', 10, -360, 90, 40, 'BANANE'), ('#795548', -10, -420, 60, 60, 'CAFFÈ')]
def cart(x, t, tip):
    sw = .04 * math.sin(t * 7) if t < TIP() else 0
    c.save(); c.translate(x + 120, FL - 30); c.rotate(-tip * 1.35); c.translate(-120, 0)
    # ruote
    for d in (-110, 110): ellipse(c, d, 0, 22, 22); fs('#263238', 4)
    # cestello
    c.move_to(-150, -60); c.line_to(150, -60); c.line_to(170, -250); c.line_to(-170, -250); c.close_path(); fs('#CFD8DC', 6)
    for k in range(1, 6):
        xx = -150 + k * 50; c.move_to(xx, -60); c.line_to(xx * 1.13, -250)
    for k in range(1, 4):
        yy = -60 - k * 48; c.move_to(-150 - k * 6, yy); c.line_to(150 + k * 6, yy)
    c.set_source_rgb(*hexc('#90A4AE')); c.set_line_width(4); c.stroke()
    c.move_to(150, -60); c.line_to(120, 0); c.move_to(-150, -60); c.line_to(-120, 0); c.set_source_rgb(*hexc('#78909C')); c.set_line_width(8); c.stroke()
    # manico verso papà (a destra)
    c.move_to(170, -250); c.line_to(235, -300); c.set_source_rgb(*hexc('#78909C')); c.set_line_width(10); c.stroke()
    rrect(c, 222, -318, 40, 24, 10); fs('#E53935', 3)
    # la montagna di spesa, che traballa
    if tip < .05:
        c.save(); c.translate(0, -250); c.rotate(sw); c.scale(1.6, 1.6)
        for col, dx, dy, w, h, lab in ITEMS:
            c.save(); c.translate(dx + sw * dy * .3, dy); rrect(c, -w / 2, -h, w, h, 8); fs(col, 5)
            if lab: text(c, lab, 0, -h / 2 + 7, 15, '#FFFFFF', col, 0)
            c.restore()
        c.restore()
    c.restore()
def flying(t):
    if t < TIP(): return
    v = t - TIP()
    for i, (col, dx, dy, w, h, lab) in enumerate(ITEMS):
        vx = -260 - (i * 53) % 260; vy = -420 - (i * 71) % 300
        x = AX - 230 + dx + vx * v; y = FL - 280 + dy * .5 + vy * v + 1100 * v * v
        if y > FL - h / 2 - 4: y = FL - h / 2 - 4
        c.save(); c.translate(x, y); c.rotate(v * 5 * (1 if i % 2 else -1) if y < FL - h / 2 - 4 else 1.57 * (i % 2))
        rrect(c, -w / 2, -h / 2, w, h, 8); fs(col, 5)
        if lab: text(c, lab, 0, 7, 15, '#FFFFFF', col, 0)
        c.restore()
    for j in range(9):   # arance che rotolano
        x = AX - 200 - (120 + j * 45) * min(1, v * 1.2) - 60 * v
        ellipse(c, x, FL - 20, 20, 20); fs('#FB8C00', 4)
def orange_head(t, hx, top):
    if t < TIP() + .2: return
    u = seg(t, TIP() + .2, HIT())
    if u < 1:
        x = AX - 300 + (hx - AX + 300) * u; y = FL - 300 - 500 * math.sin(math.pi * u * .9) + (top - FL + 300) * u
        ellipse(c, x, y, 26, 26); fs('#FB8C00', 5)
    elif t < HIT() + 1.0:
        v = t - HIT(); ellipse(c, hx + 200 * v, top - 300 * v + 900 * v * v, 26, 26); fs('#FB8C00', 5)
def back(t, G, A):
    xmas_tree(-400)
    A['st']['outfit'] = dict(COAT)
def front_(t):
    front_capture(t)
    x = papa_x(t)
    if t >= BACK():
        tip = ease_io(seg(t, TIP(), TIP() + .35)) if t >= TIP() else 0
        cart(x - 330, t, tip)
    flying(t)
def props_(t, G, A):
    del HAND_LOG[:]
    S = A['S']; hx, hy = head_of('papa', A['x'], S, A.get('jy', 0))
    if CARD() <= t < BACK():
        k = ease_out_back(seg(t, CARD(), CARD() + .3), 1.4)
        c.rectangle(-500, -500, 3000, 2500); c.set_source_rgba(1, .84, .2, .92); c.fill()
        text(c, 'POCO DOPO...', 1240, 560, 110 * k + 1, '#FFFFFF', '#E65100', 10)
    if TIP() <= t < TIP() + .8:
        text(c, 'CRASH!', AX - 380, FL - 380, 110 * ease_out_back(seg(t, TIP(), TIP() + .2), 1.7) + 1, '#FFFFFF', '#E53935', 10)
    orange_head(t, hx, hy - 215 * S)
    if HIT() <= t < HIT() + 1.0:
        text(c, 'BONK!', hx + 190, hy - 250 * S, 90 * ease_out_back(seg(t, HIT(), HIT() + .2), 1.6) + 1, '#FFFFFF', '#FB8C00', 8)
        for j in range(3):
            a = t * 7 + j * 2.1
            sticker(c, '⭐', hx + 150 * math.cos(a), hy - 280 * S + 40 * math.sin(a), 44)
PUSH = ((-150, Y - 500), (-260, Y - 470), -1.5, 'fist', -1, .6, .1), ((150, Y - 500), (-120, Y - 470), -1.5, 'fist', -1, .6, .1)
def p_in(G, A, t):
    A['x'] = papa_x(t); G['x'] = GX
    A['jy'] = 0; A['st']['lean'] = .02 * math.sin(t * 3)
    A['st'].update(look=-.9, smile=1, lid=.1, brows=BROWS['raised'], armL=ADULT['proud']['L'] if 'proud' in ADULT else ADULT['rest']['L'], armR=ADULT['explain']['R'])
    if OUT0() <= t < OUT1():
        stride(A, 'papa', t, OUT0(), OUT1(), 1, speed=11, amp=.8)
        A['st'].update(armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['jy'] = 4 * abs(math.sin(t * 5))
    G['st'].update(look=.9, smile=.6, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_back(G, A, t):
    A['x'] = papa_x(t); A['jy'] = 0
    stride(A, 'papa', t, BACK(), IN1(), -1, speed=10, amp=.7)
    A['st'].update(look=-.9, smile=1, lid=.2, brows=BROWS['raised'], armL=PUSH[0], armR=PUSH[1])
    A['st']['lean'] = -.1
    G['st'].update(look=.9, smile=-.2, lid=0, brows=BROWS['shock'], shockface=t > BACK() + .6, armL=G2['shock']['L'], armR=G2['shock']['R'])
    G['jy'] = 20 * math.sin(math.pi * seg(t, BACK() + .6, BACK() + 1.0))
def p_g1(G, A, t):
    A['x'] = AX; A['jy'] = 0; A['st']['lean'] = -.05 + .02 * math.sin(t * 3)
    A['st'].update(walk=0, walkamp=0, turn=0, look=-.9, smile=1, lid=.2, brows=BROWS['raised'], armL=PUSH[0], armR=PUSH[1])
    G['jy'] = 0
    G['st'].update(shockface=False, look=.9, smile=.3, lid=.1, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
FACEPALM = ((190, Y - 620), (60, Y - 835), -2.7, 'open', 1, 0, 1)
def p_p2(G, A, t):
    r = t - m('P2')
    if r < 1.0:      # "Nooo!": salto indietro, braccia al cielo
        A['jy'] = 45 * math.sin(math.pi * seg(r, 0, .35))
        A['st']['lean'] = .12 * math.sin(math.pi * seg(r, 0, 1.0))
        A['st'].update(look=-.9, smile=-.8, lid=0, brows=BROWS['shock'], shockface=True, armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    elif r < 1.8:    # "Il latte!": si tiene la testa, trema
        A['jy'] = 0; A['st']['lean'] = .03 * math.sin(t * 30)
        A['st'].update(look=-.5, smile=-.8, lid=0, brows=BROWS['worried'], shockface=True, armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    else:            # "L'ho dimenticato!": mano sulla fronte, si piega, occhi chiusi
        k = ease_io(seg(r, 1.8, 2.2))
        A['jy'] = -18 * k; A['st']['lean'] = -.16 * k + .03 * math.sin(t * 6)
        A['st'].update(look=-.2, smile=-.9, lid=.5 + .4 * k, brows=BROWS['worried'], shockface=False, armL=ADULT['rest']['L'], armR=FACEPALM)
    G['st'].update(look=.9, smile=.8, lid=.3, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
    if r > 1.8: G['st'].update(laugh=1, smile=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R']); G['jy'] = 8 * abs(math.sin(t * 9))
    if t >= TIP():
        A['jy'] = 0
        A['st'].update(shockface=t < TIP() + .9, armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
        G['jy'] = 30 * math.sin(math.pi * seg(t, TIP(), TIP() + .4))
        G['st'].update(shockface=t < TIP() + .6, armL=G2['shock']['L'], armR=G2['shock']['R'])
    if t >= HIT():
        A['jy'] = -22 * math.sin(math.pi * seg(t, HIT(), HIT() + .3))
        A['st']['lean'] = .1 * math.sin((t - HIT()) * 9) * math.exp(-(t - HIT()) * 1.5)
        A['st'].update(shockface=t < HIT() + .6, smile=-.5, lid=.6, brows=BROWS['worried'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
        G['st'].update(shockface=False, laugh=1 if t > HIT() + .3 else 0, smile=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
        if t > HIT() + .3: G['jy'] = 14 * abs(math.sin(t * 9))
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'G1', 'P2'], spk=['papa', 'gigi', 'papa'], punch='P2', props=props_,
            poses=[('j114_in', p_in), ('back', p_back), ('G1', p_g1), ('P2', p_p2)],
            cam=[('j114_in', (.85, 1120, 560)), (lambda: m('P1') - .05, (.85, 1120, 560)), (lambda: m('P1_end') + .05, (.72, 1240, 560)),
                 (lambda: m('back') - .05, (.68, 1000, 560)), (lambda: m('G1') - .05, (.68, 820, 560)), (lambda: m('P2') - .05, (.7, 960, 560)),
                 (lambda: m('P2_end') + .1, (.68, 820, 560))],
            burst=(880, 290, 'DIMENTICATO!', '#E65100'))
SEQ = [('mark','j114'),('mark','j114_in'),('pause',0.3),
 ('line','papa',"Vado al supermercato, compro solo il latte!",'P1'),('pause',1.5),('mark','card'),('pause',1.0),('mark','back'),('pause',1.8),
 ('line','gigi',"Papà... e il latte?",'G1'),('pause',0.3),
 ('line','papa',"Nooo! Il latte! L'ho dimenticato!",'P2'),('pause',3.0),('mark','j114_end'),('pause',1.0)]
