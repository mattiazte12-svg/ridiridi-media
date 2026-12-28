# Si smonta l'albero: papà lo schiaccia nella scatola, l'albero rimbalza su (BOING) due volte
# -> "L'anno scorso entrava!" -> Gigi: "quella è la scatola delle tue scarpe!" -> terzo rimbalzo: la stella in testa a papà
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1190, 600
TXX = 930
def P1E(): return m('P1_end')
def B1(): return m('b1')
def B2(): return m('P2_end') + .15
def B3(): return m('G1_end') + .3
BALLS = ((-90, 760, '#E53935'), (80, 790, '#FFD54F'), (-50, 640, '#42A5F5'), (60, 660, '#EC407A'), (0, 540, '#FFFFFF'))
def squash(t):
    # altezza relativa dell'albero: schiacciato mentre papà spinge, poi rimbalza con overshoot
    def push(a, b):
        return .45 + .55 * (1 - ease_io(seg(t, a, b)))
    def boing(a):
        v = t - a
        return 1 + .35 * math.exp(-v * 4) * math.sin(v * 16 + 4.71) + .0
    if t < B1() - .9: return 1.0
    if t < B1(): return push(B1() - .9, B1() - .1)
    if t < B2() - .9: return min(1.3, max(.45, boing(B1())))
    if t < B2(): return push(B2() - .9, B2() - .1)
    if t < B3() - .9: return min(1.3, max(.45, boing(B2())))
    if t < B3(): return push(B3() - .9, B3() - .1)
    return min(1.3, max(.45, boing(B3())))
def box_draw():
    rrect(c, TXX - 120, FL - 120, 240, 120, 6); fs('#D7A86E', 6)
    text(c, 'SCARPE N. 43', TXX, FL - 50, 28, '#5D4037', '#D7A86E', 0)
def tree(t):
    k = squash(t)
    c.save(); c.translate(TXX, FL - 110); c.scale(1 + .25 * (1 - k), k); c.translate(-TXX, -(FL - 110))
    for (y0, y1, w) in ((520, FL - 110, 220), (420, 640, 170), (330, 520, 120)):
        c.move_to(TXX, y0); c.line_to(TXX - w, y1); c.line_to(TXX + w, y1); c.close_path(); fs('#2E7D32', 7)
    for dx, dy, col in BALLS:
        ellipse(c, TXX + dx, dy, 20, 20); fs(col, 4)
    if t < B2() + .1:
        c.move_to(TXX, 270)
        for i in range(1, 10):
            a = -math.pi / 2 + i * math.pi / 5; r = 55 if i % 2 == 0 else 24
            c.line_to(TXX + r * math.cos(a), 325 + r * math.sin(a))
        c.close_path(); fs('#FFD54F', 5)
    c.restore()
def star(x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(0, -55)
    for i in range(1, 10):
        a = -math.pi / 2 + i * math.pi / 5; r = 55 if i % 2 == 0 else 24
        c.line_to(r * math.cos(a), r * math.sin(a))
    c.close_path(); fs('#FFD54F', 5); c.restore()
def back(t, G, A):
    pass
def front_(t):
    tree(t)
    box_draw()
    front_capture(t)
def props_(t, G, A):
    del HAND_LOG[:]
    S = A['S']; hx, hy = head_of('papa', A['x'], S, A.get('jy', 0))
    for b in (B1(), B2(), B3()):
        if b <= t < b + .7:
            text(c, 'BOING!', TXX - 230, 330, 100 * ease_out_back(seg(t, b, b + .2), 1.7) + 1, '#FFFFFF', '#2E7D32', 9)
    # la stella vola in testa a papà al secondo rimbalzo
    if t >= B2() + .1:
        u = seg(t, B2() + .1, B2() + .7)
        x = TXX + (hx - TXX) * u; y = 300 + (hy - 250 * S - 300) * u - 220 * math.sin(math.pi * u)
        star(x, y, 1.0, (1 - u) * 8 + .2 * math.sin(t * 3))
        if B2() + .7 <= t < B2() + 1.3: text(c, 'TIN!', hx + 150, hy - 260 * S, 70, '#FFFFFF', '#FBC02D', 7)
    if t >= B3():
        dk = math.exp(-(t - B3()) * 2)
        if t < B3() + 1.4:
            for j in range(3):
                a = t * 7 + j * 2.1
                sticker(c, '⭐', hx + 150 * math.cos(a), hy - 300 * S + 40 * math.sin(a), 40)
PUSH = ((-150, Y - 520), (-250, Y - 520), -1.6, 'open', -1, .6, .1)
def pushing(t):
    for b in (B1(), B2(), B3()):
        if b - .9 <= t < b: return True
    return False
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['jy'] = 0
    p = pushing(t)
    A['st']['lean'] = -.18 if p else .02 * math.sin(t * 3)
    A['st'].update(look=-.9, smile=.8 if not p else -.2, lid=.1, brows=BROWS['raised'] if not p else BROWS['angry'], armL=PUSH if p else ADULT['rest']['L'], armR=ADULT['proud']['R'] if not p else PUSH)
    G['jy'] = 4 * abs(math.sin(t * 5))
    G['st'].update(look=.9, smile=.6, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def react(G, A, t, b):
    if b <= t < b + 1.0:
        A['jy'] = 30 * math.sin(math.pi * seg(t, b, b + .3)); A['st']['lean'] = .14 * math.exp(-(t - b) * 3)
        A['st'].update(shockface=True, brows=BROWS['shock'], armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
        G['jy'] = 26 * math.sin(math.pi * seg(t, b, b + .4))
        return True
    return False
def p_b1(G, A, t):
    p = pushing(t)
    A['jy'] = 0; A['st']['lean'] = -.18 if p else 0
    A['st'].update(shockface=False, look=-.9, smile=-.3, brows=BROWS['angry'], armL=PUSH if p else ADULT['shrug']['L'], armR=PUSH if p else ADULT['shrug']['R'])
    G['jy'] = 0; G['st'].update(look=.9, smile=.8, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
    react(G, A, t, B1()); react(G, A, t, B2())
def p_g1(G, A, t):
    A['jy'] = 0; A['st']['lean'] = 0
    p = pushing(t)
    A['st'].update(shockface=False, look=-.9, smile=-.4, lid=.3, brows=BROWS['worried'], armL=PUSH if p else ADULT['rest']['L'], armR=PUSH if p else ADULT['rest']['R'])
    if p: A['st']['lean'] = -.18
    G['jy'] = 6 * abs(math.sin(t * 7))
    G['st'].update(look=.9, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
    if react(G, A, t, B2()): pass
    if t >= B3():
        react(G, A, t, B3())
        G['st'].update(laugh=1 if t > B3() + .3 else 0, smile=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
        if t > B3() + .3: G['jy'] = 14 * abs(math.sin(t * 9))
def hat_star(t):
    def hk(hy):
        if t >= B2() + .7:
            star(0, hy - 250, 1.0, .2 * math.sin(t * 3))
    return hk
SPEC0 = None
def back(t, G, A):
    A['st']['outfit'] = dict(hat=hat_star(t))
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'P2', 'G1'], spk=['papa', 'papa', 'gigi'], punch='G1', props=props_,
            poses=[('j113_in', p_in), ('b1', p_b1), ('G1', p_g1)],
            cam=[('j113_in', (.78, 1060, 560)), (lambda: m('P1') - .05, (.78, 1060, 560)), (lambda: m('b1') - .9, (.75, 1040, 540)),
                 (lambda: m('P2') - .05, (.8, 1080, 540)), (lambda: m('P2_end') + .05, (.75, 1040, 540)), (lambda: m('G1') - .05, (.72, 900, 560)),
                 (lambda: m('G1_end') + .1, (.75, 1040, 540))],
            burst=(880, 290, 'SCARPE N. 43!', '#5D4037'))
SEQ = [('mark','j113'),('mark','j113_in'),('pause',0.3),
 ('line','papa',"Le feste sono finite! Si smonta l'albero!",'P1'),('pause',1.0),('mark','b1'),('pause',1.0),
 ('line','papa',"Ma come? L'anno scorso entrava!",'P2'),('pause',1.6),
 ('line','gigi',"Papà, quella è la scatola delle tue scarpe!",'G1'),('pause',3.0),('mark','j113_end'),('pause',1.0)]
