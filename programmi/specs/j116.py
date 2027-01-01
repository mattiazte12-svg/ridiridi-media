# La bici senza rotelle: papà corre tenendo il sellino -> "Tranquillo, ti tengo io!" -> DIECI MINUTI DOPO...
# Gigi: "Papà, adesso puoi lasciarmi!" -> papà sudato: "Ti ho lasciato da dieci minuti... sto correndo e basta!"
# -> Gigi se ne va: "Ciao papà! Ci vediamo a casa!" -> papà crolla a terra senza fiato
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 700, 1130
def CARD(): return m('card')
def GO(): return m('go')
def CRASH(): return m('crash')
def speed(t):
    # velocità di scorrimento del paesaggio (px/s): corrono sul posto, il mondo scorre
    v = 520
    if t >= CRASH(): v *= max(0, 1 - seg(t, CRASH(), CRASH() + .5))
    return v
def scroll(t):
    # integrale di speed (a tratti)
    tc = CRASH()
    if t < tc: return 520 * t
    u = min(t - tc, .5)
    return 520 * tc + 520 * (u - u * u)
# --- pedalata: i piedi di Gigi girano sui pedali
_leg_foot0 = leg_foot
def leg_foot(st, s_, hx, hy, fx0, fy0):
    ph = st.get('pedal')
    if ph is None: return _leg_foot0(st, s_, hx, hy, fx0, fy0)
    a = ph + (0 if s_ > 0 else math.pi)
    return 14 + 38 * math.cos(a), fy0 + 14 + 38 * math.sin(a)
def bg_parco(t):
    sky('#7EC8FF', '#CFEFFF')
    ellipse(c, 1700, 170, 90, 90); c.set_source_rgb(*hexc('#FFE14D')); c.fill_preserve(); c.set_source_rgb(*hexc('#FFB800')); c.set_line_width(8); c.stroke()
    sc = scroll(t)
    for i, (x, y, s) in enumerate(((300, 180, 1.0), (900, 120, .8), (1350, 230, .7))): cloud_shape((x - sc * .05 + t * 10) % 2300 - 150, y, s)
    # colline lontane (parallasse lenta)
    for k in range(4):
        x = (k * 800 - sc * .15) % 3200 - 600
        ellipse(c, x, 900, 520, 260); c.set_source_rgb(*hexc('#9ED68A')); c.fill()
    c.rectangle(0, 860, 1920, 240); c.set_source_rgb(*hexc('#7CC46A')); c.fill()
    # alberi e lampioni del parco (parallasse media)
    for k in range(6):
        x = (k * 520 - sc * .6) % 3120 - 300
        if k % 3 == 2:
            rrect(c, x - 9, 520, 18, 400, 6); fill_stroke(c, '#546E7A', 5)
            ellipse(c, x, 510, 34, 26); fill_stroke(c, '#FFF59D', 6)
        else:
            rrect(c, x - 24, 660, 48, 260, 10); fill_stroke(c, '#8B5A3C', 7)
            for dx, dy, r in ((0, -40, 120), (-80, 30, 92), (80, 30, 96)): ellipse(c, x + dx, 620 + dy, r, r)
            c.set_source_rgb(*hexc('#4FAE4A')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    # siepe
    for k in range(14):
        x = (k * 160 - sc * .8) % 2240 - 160
        ellipse(c, x, 925, 100, 55); fill_stroke(c, '#3E9A44', 6)
    # vialetto (scorre alla velocità dei personaggi)
    c.rectangle(0, 950, 1920, 130); c.set_source_rgb(*hexc('#D9C29A')); c.fill()
    c.move_to(0, 950); c.line_to(1920, 950); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    for k in range(12):
        x = (k * 210 - sc) % 2520 - 300
        ellipse(c, x, 1030, 26, 8); c.set_source_rgba(*hexc('#B89C6E'), 1); c.fill()
def bike(x, S, t, wob):
    """Bici rossa di Gigi, centrata sul sellino x; ruote al suolo."""
    c.save(); c.translate(x, FL); c.scale(S, S); c.rotate(wob)
    R = 105; rx, fx = -175, 185; ay = -R
    rot = scroll(t) / (R * S) if t < GO() else (scroll(t) + gigi_dx(t)) / (R * S)
    for wx in (rx, fx):
        c.save(); c.translate(wx, ay)
        ellipse(c, 0, 0, R, R); fs('#263238', 0); ellipse(c, 0, 0, R - 16, R - 16); c.set_source_rgb(*hexc('#ECEFF1')); c.fill()
        ellipse(c, 0, 0, R, R); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        ellipse(c, 0, 0, R - 16, R - 16); c.stroke()
        c.rotate(rot)
        for k in range(6):
            c.move_to(0, 0); c.line_to((R - 18) * math.cos(k * math.pi / 3), (R - 18) * math.sin(k * math.pi / 3))
        c.set_source_rgb(*hexc('#90A4AE')); c.set_line_width(5); c.stroke()
        ellipse(c, 0, 0, 14, 14); fs('#B0BEC5', 4)
        c.restore()
    bb = (10, ay + 10); seat = (-60, ay - 135); head = (140, ay - 150)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for (p, q) in ((bb, (rx, ay)), ((rx, ay), seat), (seat, bb), (bb, head), (seat, (head[0] - 10, head[1] + 10)), (head, (fx, ay))):
        c.move_to(*p); c.line_to(*q)
    c.set_source_rgb(*INK); c.set_line_width(30); c.stroke()
    for (p, q) in ((bb, (rx, ay)), ((rx, ay), seat), (seat, bb), (bb, head), (seat, (head[0] - 10, head[1] + 10)), (head, (fx, ay))):
        c.move_to(*p); c.line_to(*q)
    c.set_source_rgb(*hexc('#E53935')); c.set_line_width(18); c.stroke()
    # manubrio
    c.move_to(head[0], head[1]); c.line_to(head[0] + 10, head[1] - 60); c.line_to(head[0] - 40, head[1] - 80)
    c.set_source_rgb(*INK); c.set_line_width(20); c.stroke()
    c.move_to(head[0], head[1]); c.line_to(head[0] + 10, head[1] - 60); c.line_to(head[0] - 40, head[1] - 80)
    c.set_source_rgb(*hexc('#B0BEC5')); c.set_line_width(10); c.stroke()
    ellipse(c, head[0] - 44, head[1] - 80, 20, 14); fs('#1E88E5', 5)
    # sellino
    c.move_to(seat[0] - 70, seat[1] - 6); c.curve_to(seat[0] - 60, seat[1] - 34, seat[0] + 40, seat[1] - 34, seat[0] + 56, seat[1] - 14)
    c.curve_to(seat[0] + 30, seat[1] + 8, seat[0] - 50, seat[1] + 10, seat[0] - 70, seat[1] - 6); c.close_path(); fs('#37474F', 6)
    c.restore()
def gigi_dx(t):
    # Gigi che se ne va pedalando più veloce
    if t < GO(): return 0
    r = t - GO()
    return 200 * r * r + 120 * r
HOLD = ((215, Y - 420), (335, Y - 335), 0.5, 'open', 1, .2, .6)    # braccio teso in avanti a tenere il sellino
TIRED_R = ((215, Y - 470), (320, Y - 470), 0.1, 'open', 1, .2, .6)
CUR_GA = [None, None]
def back(t, G, A):
    CUR_GA[0], CUR_GA[1] = G, A
    A['st']['outfit'] = dict(hat=sweat(t))
    bike(G['x'] - 10 * G['S'], G['S'] * .95, t, G.get('_wob', 0))
def sweat(t):
    def hk(hy):
        if t >= m('tired'):
            for j in range(4):
                d = ((t * 1.6 + j * .25) % 1)
                ellipse(c, -150 + j * 100, hy - 140 + 80 * d, 12, 17); c.set_source_rgba(.55, .8, 1, .95 * (1 - d)); c.fill()
    return hk
def front_(t):
    front_capture(t)
def props_(t, G, A):
    del HAND_LOG[:]
    if CARD() <= t < m('tired'):
        u = seg(t, CARD(), CARD() + .25) * (1 - seg(t, m('tired') - .25, m('tired')))
        c.save(); c.set_source_rgba(0, 0, 0, .55 * u); c.paint(); c.restore()
        text(c, 'DIECI MINUTI', 960, 500, int(110 * (.6 + .4 * u)), '#FFFFFF', '#FF7043', 9)
        text(c, 'DOPO...', 960, 630, int(110 * (.6 + .4 * u)), '#FFFFFF', '#FF7043', 9)
    if m('tired') <= t < CRASH():
        r = (t - m('tired'))
        if int(r * 2.2) % 2 == 0:
            text(c, 'UFF! UFF!', A['x'] - 20, FL - 880 * A['S'], 54, '#FFFFFF', '#E53935', 6)
    if t >= CRASH() + .5:
        text(c, 'SENZA FIATO!', 900, 560, 80, '#FFFFFF', '#5C6BC0', 7)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    # Gigi sulla bici: seduto sul sellino, pedala
    bike_S = G['S'] * .95
    G['jy'] = 92 * G['S']
    wob = .04 * math.sin(t * 5.3) if t < CARD() else .012 * math.sin(t * 3)
    G['st'].update(pedal=t * 9, turn=.55, look=.9, lean=wob, armL=G2['rest']['L'],
                   armR=((150, Y - 300), (205, Y - 270), 0.2, 'open', 1, .2, .6))
    if t < CARD():
        G['st'].update(smile=-.3, brows=BROWS['worried'], lid=0)
    else:
        G['st'].update(smile=.9, brows=BROWS['raised'], lid=.25)
    G['_wob'] = wob
    stride(A, 'papa', t, -1, CRASH() - .2, 1, speed=12, amp=.9, bob=14, lean=.08)
    if t < CARD():
        A['st'].update(look=.9, smile=.7, brows=BROWS['raised'], armR=HOLD)
    else:
        A['st'].update(look=.9, smile=-.3, lid=.3, brows=BROWS['worried'], tongue=1)
def p_g2(G, A, t):
    p_in(G, A, t)
    G['st'].update(look=-.9, turn=.2)
def p_p2(G, A, t):
    p_in(G, A, t)
    G['st'].update(look=-.9, turn=.2, smile=-.1, brows=BROWS['puzzled'])
    A['st'].update(look=.9, smile=-.5, lid=.35, brows=BROWS['worried'])
def p_go(G, A, t):
    p_in(G, A, t)
    G['x'] = GX + gigi_dx(t)
    G['st'].update(pedal=t * 9 + (t - GO()) ** 2 * 8, smile=1, lid=.3, brows=BROWS['raised'], look=-.7, turn=.4,
                   armL=((-150, Y - 390), (-200, Y - 470), -math.pi / 2 - .4, 'open', -1, 0, 1))
    A['st'].update(look=.9, smile=-.6, brows=BROWS['worried'], shockface=True)
def p_crash(G, A, t):
    p_go(G, A, t)
    r = t - CRASH()
    A['st'].update(walk=0, walkamp=0, turn=.6, look=.8, tongue=1)
    k = ease_out_bounce(seg(r, .0, .7)) if 'ease_out_bounce' in globals() else ease_io(seg(r, 0, .6))
    A['st']['lean'] = 1.38 * k
    A['jy'] = 0
    A['st'].update(closed=True, smile=-.4, brows=BROWS['worried'], shockface=False,
                   armL=((-205, Y - 600), (-260, Y - 700), -math.pi / 2 - .3, 'open', -1, 0, 1),
                   armR=((205, Y - 600), (260, Y - 700), -math.pi / 2 + .3, 'open', 1, 0, 1))
SPEC = dict(bg=bg_parco, back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['G1', 'P1', 'G2', 'P2', 'G3'], spk=['gigi', 'papa', 'gigi', 'papa', 'gigi'], punch='P2', props=props_,
            poses=[('j116_in', p_in), ('G2', p_g2), ('P2', p_p2), ('go', p_go), ('crash', p_crash)],
            cam=[('j116_in', (.8, 950, 690))] + [(lambda k=k: m(k) - .1, (.8, 950, 690)) for k in ('G1','P1','G2','P2','G3')] + [(lambda k=k: m(k + '_end') + .05, (.8, 950, 690)) for k in ('G1','P1','G2','P2','G3')] + [(lambda: m('crash'), (.8, 1040, 690)), (lambda: m('j116_end') + .4, (.8, 1040, 690))],
            burst=(800, 900, 'DIECI MINUTI!', '#FF7043'))
SEQ = [('mark','j116'),('mark','j116_in'),('pause',0.4),
 ('line','gigi',"Papà, tienimi forte! Non lasciarmi!",'G1'),('pause',0.3),
 ('line','papa',"Tranquillo, ti tengo io!",'P1'),('pause',0.5),('mark','card'),('pause',1.5),('mark','tired'),('pause',0.6),
 ('line','gigi',"Papà, adesso puoi lasciarmi!",'G2'),('pause',0.3),
 ('line','papa',"Ti ho lasciato da dieci minuti... sto correndo e basta!",'P2'),('pause',0.3),('mark','go'),
 ('line','gigi',"Ciao papà! Ci vediamo a casa!",'G3'),('pause',0.1),('mark','crash'),('pause',2.4),('mark','j116_end'),('pause',1.0)]
