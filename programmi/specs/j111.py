# La sciarpa infinita della nonna: Gigi tira, papà gira come una trottola -> "Basta! Mi gira la testa!"
# -> "la nonna dice che è solo la prima parte!" -> rotola dentro un gomitolo gigante
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1180, 700
def PULL(): return m('pull')
def STOP(): return PULL() + 2.2
def BALL(): return m('G2_end') + .3
def gigi_x(t):
    return GX - 420 * ease_io(seg(t, PULL(), STOP()))
def spin(t):
    if PULL() <= t < STOP():
        return (t - PULL()) * 3.2 * (1 - .5 * seg(t, STOP() - .8, STOP()))
    return 0
def scarf_strip(x0, y0, x1, y1, t, n=26):
    c.set_line_width(26); c.set_line_cap(1)
    pts = []
    for i in range(n + 1):
        u = i / n
        x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u + 60 * math.sin(math.pi * u) + 10 * math.sin(u * 20 + t * 6)
        pts.append((x, y))
    for i in range(n):
        c.move_to(*pts[i]); c.line_to(*pts[i + 1]); c.set_source_rgb(*hexc('#C62828' if i % 2 else '#2E7D32')); c.stroke()
def pile(x, k):
    for j in range(int(10 * k)):
        ellipse(c, x + (j % 4 - 1.5) * 34, FL - 18 - (j // 4) * 20, 46, 16); c.set_source_rgb(*hexc('#C62828' if j % 2 else '#2E7D32')); c.fill()
def props_(t, G, A):
    del HAND_LOG[:]
    S = A['S']; hx, hy = head_of('papa', A['x'], S, A.get('jy', 0))
    gx, ghy = head_of('gigi', G['x'], G['S'], G.get('jy', 0))
    neck = (hx - 6, hy + 222 * S)
    hand = (gx + 70, ghy + 300 * G['S'])
    pk = seg(t, PULL(), STOP())
    if pk > 0: pile((neck[0] + hand[0]) / 2, pk)
    scarf_strip(neck[0], neck[1], hand[0], hand[1], t)
    # giro della sciarpa al collo
    c.save(); c.translate(*neck)
    rrect(c, -70, -20, 140, 40, 18); fs('#C62828', 5)
    for k in range(4):
        off = ((spin(t) * 140 + k * 35) % 140) - 70
        c.rectangle(off, -18, 10, 36); c.set_source_rgb(*hexc('#2E7D32')); c.fill()
    c.restore()
    if PULL() + .2 <= t < STOP():
        text(c, 'GIRA GIRA!', hx, hy - 260 * S, 70, '#FFFFFF', '#6A1B9A', 7)
    if STOP() <= t < m('G2'):
        for j in range(3):
            a = t * 7 + j * 2.1
            sticker(c, '⭐', hx + 140 * math.cos(a), hy - 220 * S + 40 * math.sin(a), 44)
    if t >= BALL():
        u = seg(t, BALL(), BALL() + 1.0)
        bx = 1750 - (1750 - (A['x'] + 170)) * ease_io(u)
        c.save(); c.translate(bx, FL - 110); c.rotate(-u * 9)
        ellipse(c, 0, 0, 110, 110); fs('#C62828', 7)
        for k in range(5):
            c.move_to(-100, -60 + k * 30); c.curve_to(-30, -100 + k * 30, 30, -20 + k * 30, 100, -60 + k * 30)
        c.set_source_rgb(*hexc('#8E0000')); c.set_line_width(5); c.stroke(); c.restore()
        if BALL() + 1.0 <= t < BALL() + 1.6: text(c, 'TUMP!', A['x'] + 220, FL - 290, 80, '#FFFFFF', '#C62828', 8)
def back(t, G, A):
    xmas_tree(300)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['jy'] = 0; A['st']['lean'] = .02 * math.sin(t * 3)
    A['st'].update(look=-.9, smile=1, lid=.1, brows=BROWS['raised'], armL=ADULT['proud']['L'] if 'proud' in ADULT else ADULT['rest']['L'], armR=ADULT['proud']['R'])
    G['jy'] = 4 * abs(math.sin(t * 6))
    G['st'].update(look=.9, smile=1, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
def p_pull(G, A, t):
    G['x'] = gigi_x(t)
    stride(G, 'gigi', t, PULL(), STOP(), -1, speed=12, amp=.8)
    G['st'].update(look=.9, turn=0, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['explain']['L'] if 'explain' in G2 else G2['rest']['L'], armR=G2['explain']['R'])
    sp = spin(t)
    A['st']['turn'] = math.sin(sp * 6.28)
    A['st']['look'] = -1 if math.cos(sp * 6.28) > 0 else 1
    A['jy'] = 10 * abs(math.sin(sp * 6.28))
    A['st']['lean'] = .06 * math.sin(sp * 12)
    A['st'].update(shockface=True, brows=BROWS['shock'], armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    if t >= STOP():
        A['st'].update(turn=0, shockface=False, look=-.9)
def dizzy(A, t, k=1):
    A['st']['lean'] = .14 * k * math.sin(t * 5)
    A['st'].update(turn=0, look=math.sin(t * 6), lid=.5, smile=-.5, brows=BROWS['worried'], armL=ADULT['shrug']['L'], armR=ADULT['shrug']['R'])
def p_p2(G, A, t):
    G['x'] = gigi_x(t); G['jy'] = 0
    G['st'].update(walk=0, walkamp=0, look=.9, smile=1, lid=.3, armL=G2['rest']['L'], armR=G2['explain']['R'])
    A['jy'] = 0; dizzy(A, t)
def p_g2(G, A, t):
    G['x'] = gigi_x(t); G['jy'] = 6 * abs(math.sin(t * 7))
    G['st'].update(look=.9, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
    A['jy'] = 0; dizzy(A, t, .5)
    if t >= BALL() + 1.0:
        A['jy'] = 40 * math.sin(math.pi * seg(t, BALL() + 1.0, BALL() + 1.35))
        A['st'].update(look=1, shockface=t < BALL() + 1.8, smile=-.6, brows=BROWS['shock'], armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
        G['st'].update(laugh=1, smile=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R']); G['jy'] = 14 * abs(math.sin(t * 9))
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['G1', 'P1', 'P2', 'G2'], spk=['gigi', 'papa', 'papa', 'gigi'], punch='G2', props=props_,
            poses=[('j111_in', p_in), ('pull', p_pull), ('P2', p_p2), ('G2', p_g2)],
            cam=[('j111_in', (.72, 940, 560)), (lambda: m('G1') - .05, (.72, 940, 560)), (lambda: m('P1') - .05, (.8, 1080, 560)),
                 (lambda: m('pull') - .05, (.68, 820, 560)), (lambda: m('P2') - .05, (.8, 1100, 540)), (lambda: m('G2') - .05, (.68, 820, 560)),
                 (lambda: m('G2_end') + .1, (.68, 1060, 560))],
            burst=(880, 290, 'PRIMA PARTE!', '#C62828'))
SEQ = [('mark','j111'),('mark','j111_in'),('pause',0.3),
 ('line','gigi',"Papà, la sciarpa della nonna è lunghissima!",'G1'),('pause',0.2),
 ('line','papa',"Tira pure, Gigi! Vediamo quanto è lunga!",'P1'),('pause',0.1),('mark','pull'),('pause',2.4),
 ('line','papa',"Basta! Mi gira la testa!",'P2'),('pause',0.3),
 ('line','gigi',"Papà, la nonna dice che questa è solo la prima parte!",'G2'),('pause',3.0),('mark','j111_end'),('pause',1.0)]
