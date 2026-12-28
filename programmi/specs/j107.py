# La tombola: papà estrae il primo numero (90) -> Gigi "Tombola!" -> "è uscito un numero solo!"
# -> "sulla mia cartella ho scritto tutti novanta!" -> papà lancia il sacchetto: pioggia di numeri, uno gli resta in testa
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1180, 640
def NUM(): return m('num')
def THROW(): return m('G2_end') + .3
def sack(x, y, t, shake):
    c.save(); c.translate(x, y); c.rotate(.12 * math.sin(t * 22) if shake else 0)
    c.move_to(-60, -10); c.curve_to(-80, 90, 80, 90, 60, -10); c.close_path(); fs('#C62828', 6)
    c.move_to(-48, -10); c.curve_to(-20, -40, 20, -40, 48, -10); c.set_source_rgb(*hexc('#8E0000')); c.set_line_width(8); c.stroke()
    rrect(c, -56, -18, 112, 16, 6); fs('#FFD54F', 4)
    c.restore()
def token(x, y, s, n='90', rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ellipse(c, 0, 0, 34, 34); fs('#FFE0B2', 5)
    text(c, n, 0, 12, 34, '#C62828', '#FFE0B2', 0)
    c.restore()
def card(x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -150, -90, 300, 180, 14); fs('#FFFFFF', 6)
    text(c, 'CARTELLA', 0, -60, 24, '#1565C0', '#FFFFFF', 0)
    for r in range(3):
        for k in range(5):
            cx, cy = -120 + k * 60, -22 + r * 48
            rrect(c, cx - 26, cy - 20, 52, 40, 6); fs('#E3F2FD', 2)
            text(c, '90', cx, cy + 10, 26, '#C62828', '#E3F2FD', 0)
            ellipse(c, cx + 14, cy - 8, 9, 6); fs('#6D4C41', 2)
    c.restore()
RAIN = [((j * 137) % 900 + 600, (j * 53) % 400, ['90', '7', '22', '13', '48', '77', '3', '55'][j % 8]) for j in range(22)]
def props_(t, G, A):
    del HAND_LOG[:]
    ph = hand(PH, 'L')
    S = A['S']; hx, hy = head_of('papa', A['x'], S)
    gx, ghy = head_of('gigi', G['x'], G['S'])
    # sacchetto in mano a papà (fino al lancio)
    if ph and t < THROW():
        sack(ph[0], ph[1] + 40, t, t < NUM())
    if THROW() <= t < THROW() + .4 and ph:
        u = seg(t, THROW(), THROW() + .4); sack(ph[0] + 100 * u, ph[1] - 700 * u, t, True)
    # numero estratto: vola su e si ingrandisce
    if NUM() <= t < m('G1') + .4 and ph:
        u = ease_out_back(seg(t, NUM(), NUM() + .4), 1.5)
        token(ph[0] - 60 * u, ph[1] - 40 - 260 * u, 1 + 1.6 * u)
    # cartella di Gigi
    big = ease_io(seg(t, m('G2'), m('G2') + .4)) * (1 - ease_io(seg(t, m('G2_end') + .2, m('G2_end') + .5)))
    jump = 60 * math.sin(math.pi * seg(t, m('G1'), m('G1') + .5))
    card(gx + 10 + 90 * big, ghy + 230 - jump - 50 * big, .62 + .5 * big)
    if m('G1') <= t < m('G1') + .9:
        text(c, 'TOMBOLA!', gx, ghy - 230, 90 * ease_out_back(seg(t, m('G1'), m('G1') + .25), 1.7) + 1, '#FFFFFF', '#1565C0', 9)
    # pioggia di numeri
    if t >= THROW() + .35:
        v = t - THROW() - .35
        for j, (x0, d, n) in enumerate(RAIN):
            y = -80 - d + 900 * v * v + 300 * v
            if y < FL - 30: token(x0, y, 1.0, n, t * 6 + j)
            else: token(x0, FL - 30, 1.0, n, j)
        # uno resta in testa a papà
        u = seg(t, THROW() + .35, THROW() + .9)
        token(hx + 10, -60 + (hy - 230 * S + 60) * u * u if u < 1 else hy - 230 * S, 1.3, '90', 0 if u >= 1 else t * 8)
        if THROW() + .9 <= t < THROW() + 1.6:
            text(c, 'TOC!', hx - 150, hy - 260 * S, 80, '#FFFFFF', '#C62828', 8)
def arm_shake(t):
    dy = 35 * math.sin(t * 22) if t < NUM() else 0
    return ((-150, Y - 520 + dy * .4), (-190, Y - 420 + dy), -1.4, 'fist', -1, .6, .1)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['jy'] = 5 * abs(math.sin(t * 11)); A['st']['lean'] = .03 * math.sin(t * 11)
    A['st'].update(look=-.9, smile=1, lid=.1, brows=BROWS['raised'], armL=arm_shake(t), armR=ADULT['proud']['R'])
    G['jy'] = 8 * abs(math.sin(t * 6))
    G['st'].update(look=.9, smile=1, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_g1(G, A, t):
    G['jy'] = 60 * math.sin(math.pi * seg(t, m('G1'), m('G1') + .5))
    G['st'].update(look=.9, smile=1, lid=0, brows=BROWS['raised'], armL=G2['shock']['L'], armR=G2['shock']['R'])
    A['jy'] = 0
    A['st'].update(look=-.9, smile=-.3, brows=BROWS['shock'], shockface=t > m('G1') + .2, armL=arm_shake(t), armR=ADULT['shock']['R'])
def p_p2(G, A, t):
    A['st'].update(shockface=False, look=-.9, smile=-.5, brows=BROWS['angry'], armL=arm_shake(t), armR=ADULT['explain']['R'])
    A['st']['lean'] = -.06 + .03 * math.sin(t * 8); A['jy'] = 8 * abs(math.sin(t * 8))
    G['jy'] = 0; G['st'].update(look=.9, smile=.6, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_g2(G, A, t):
    A['jy'] = 0; A['st']['lean'] = .02
    A['st'].update(look=-.9, smile=-.4, lid=.2, brows=BROWS['shock'], armL=arm_shake(t), armR=ADULT['rest']['R'])
    G['jy'] = 6 * abs(math.sin(t * 7))
    G['st'].update(look=.9, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
    if t >= THROW():
        A['jy'] = 30 * math.sin(math.pi * seg(t, THROW(), THROW() + .4))
        A['st'].update(look=-.4, smile=-.6, brows=BROWS['angry'], armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    if t >= THROW() + .9:
        dk = math.exp(-(t - THROW() - .9) * 1.6)
        A['st']['lean'] = .08 * math.sin((t - THROW()) * 9) * dk
        A['st'].update(shockface=t < THROW() + 1.4, smile=-.5, brows=BROWS['worried'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
        G['st'].update(laugh=1, smile=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R']); G['jy'] = 14 * abs(math.sin(t * 9))
def back(t, G, A):
    xmas_tree(420)
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'G1', 'P2', 'G2'], spk=['papa', 'gigi', 'papa', 'gigi'], punch='G2', props=props_,
            poses=[('j107_in', p_in), ('G1', p_g1), ('P2', p_p2), ('G2', p_g2)],
            cam=[('j107_in', (.85, 1060, 560)), (lambda: m('P1') - .05, (.85, 1060, 560)), (lambda: m('G1') - .05, (.8, 900, 560)),
                 (lambda: m('P2') - .05, (.9, 1080, 540)), (lambda: m('G2') - .05, (.85, 820, 560)), (lambda: m('G2_end') + .1, (.75, 960, 540))],
            burst=(880, 290, 'TUTTI 90!', '#1565C0'))
SEQ = [('mark','j107'),('mark','j107_in'),('pause',0.3),
 ('line','papa',"Tombola di famiglia! Il primo numero è... il novanta!",'P1'),('pause',0.1),('mark','num'),('pause',0.4),
 ('line','gigi',"Ho fatto tombola!",'G1'),('pause',0.4),
 ('line','papa',"Ma come tombola? È uscito un numero solo!",'P2'),('pause',0.3),
 ('line','gigi',"Sì, ma sulla mia cartella ho scritto tutti novanta!",'G2'),('pause',2.8),('mark','j107_end'),('pause',1.0)]
