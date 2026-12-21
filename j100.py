# Il trenino: papà lo prova "solo un attimo" e non lo molla più -> "Mamma! Papà non mi presta il mio regalo!"
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1180, 600
OX, OY, RX, RY = 900, FL - 45, 270, 55
def speed(t):
    if t < m('P1') + 1.2: return 0
    return 1.2 if t < m('P2') else 2.6
PHASE = [0.0, 0.0]
def track():
    ellipse(c, OX, OY, RX + 18, RY + 12); c.set_source_rgb(*hexc('#6D4C41')); c.set_line_width(8); c.stroke()
    ellipse(c, OX, OY, RX - 18, RY - 12); c.set_source_rgb(*hexc('#6D4C41')); c.set_line_width(8); c.stroke()
def wagon(a, col, s, lead=False):
    x = OX + RX * math.cos(a); y = OY + RY * math.sin(a)
    sc = .85 + .15 * math.sin(a)
    c.save(); c.translate(x, y); c.scale(1.5 * sc * (1 if math.sin(a + math.pi / 2) > 0 else -1), 1.5 * sc)
    rrect(c, -40, -60, 80, 50, 8); fs(col, 5)
    if lead:
        rrect(c, 0, -100, 34, 44, 6); fs('#263238', 5); c.rectangle(-44, -40, 12, 22); c.set_source_rgb(*hexc('#FFD54F')); c.fill()
    for d in (-22, 22): ellipse(c, d, -8, 13, 13); fs('#263238', 4)
    c.restore()
    return x, y
def back(t, G, A): xmas_tree(560)
def front_(t):
    front_capture(t)
    track()
    # fase cumulata (integra la velocità)
    dt = t - PHASE[1]
    if dt < 0 or dt > .2: dt = 1 / 30
    PHASE[0] += speed(t) * dt; PHASE[1] = t
    a0 = PHASE[0]
    pts = sorted([(math.sin(a0 - k * .55), k) for k in range(4)])
    cols = ['#E53935', '#43A047', '#1E88E5', '#FFB300']
    for _, k in pts:
        x, y = wagon(a0 - k * .55, cols[k], 1, k == 0)
        if k == 0 and speed(t) > 0:
            for j in range(3):
                ph = (t * 1.5 + j / 3) % 1
                ellipse(c, x + 10, y - 160 - ph * 120, 16 + ph * 26, 14 + ph * 22); c.set_source_rgba(1, 1, 1, .8 * (1 - ph)); c.fill()
def props_(t, G, A):
    del HAND_LOG[:]
    ph = hand(PH, 'L')
    if ph and t >= m('P1'):
        rrect(c, ph[0] - 40, ph[1] - 50, 80, 60, 10); fs('#FFB300', 5)
        ellipse(c, ph[0] - 15, ph[1] - 20, 10, 10); fs('#E53935', 3); ellipse(c, ph[0] + 15, ph[1] - 20, 10, 10); fs('#43A047', 3)
    if t >= m('P2') and t < m('G1'):
        text(c, 'CIUF CIUF!', 950, 600, 70, '#FFFFFF', '#E53935', 7)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.9, smile=1, brows=BROWS['raised'], armL=ADULT['explain']['L'], armR=ADULT['rest']['R'])
    G['st'].update(look=.9, smile=1, lid=.1, brows=BROWS['raised'], armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
def p_p1(G, A, t):
    A['st'].update(look=-.6, smile=1, lid=.2, brows=BROWS['raised'], armL=HOLD_L1)
    G['st'].update(smile=.4, brows=BROWS['puzzled'], armL=G2['rest']['L'], armR=G2['rest']['R'])
HOLD_L1 = ((-160, Y - 470), (-230, Y - 540), -2.4, 'open', -1, .5, .2)
def p_p2(G, A, t):
    A['st'].update(look=-.4, smile=1, lid=.6, laugh=1, brows=BROWS['raised'], armL=HOLD_L1)
    G['st'].update(smile=-.4, brows=BROWS['angry'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_g1(G, A, t):
    A['st'].update(laugh=0, lid=.2, smile=1, look=-.4)
    G['st'].update(look=-.9, smile=-.5, brows=BROWS['angry'], armL=G2['shock']['L'], armR=G2['shock']['R'])
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'P2', 'G1'], spk=['papa', 'papa', 'gigi'], punch='G1', props=props_,
            poses=[('j100_in', p_in), ('P1', p_p1), ('P2', p_p2), ('G1', p_g1)],
            cam=[('j100_in', (1.0, 920, 560)), (lambda: m('P1_end') + .05, (1.0, 930, 600)), (lambda: m('P2') - .05, (1.0, 960, 580)), (lambda: m('G1') - .05, (1.0, 900, 560))],
            burst=(880, 290, 'IL MIO REGALO!', '#1E88E5'))
SEQ = [('mark','j100'),('mark','j100_in'),('pause',0.4),
 ('line','papa',"Il tuo trenino! Lo provo solo un attimo, per vedere se funziona...",'P1'),('pause',1.2),
 ('line','papa',"Ancora un giro! Ancora un giro!",'P2'),('pause',0.3),
 ('line','gigi',"Mamma! Papà non mi presta il mio regalo!",'G1'),('sfx','rimshot',0.25),('pause',2.2),('mark','j100_end'),('pause',1.1)]
