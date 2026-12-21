# La dieta: "non mangio più niente fino a Capodanno!" -> arriva il vassoio di dolci -> "a partire da domani!"
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1150, 640
TX, TY = 900, FL - 250
def TRAY(): return m('tray')
def GRAB(): return m('P2') + .3
def table():
    rrect(c, TX - 210, TY, 420, 34, 10); fs('#A1887F', 6)
    for sd in (-1, 1): rrect(c, TX + sd * 170 - 12, TY + 30, 24, FL - TY - 30, 6); fs('#8D6E63', 5)
    for dx in (-110, 90):
        ellipse(c, TX + dx, TY - 6, 70, 14); fs('#FFFFFF', 4)
        ellipse(c, TX + dx + 10, TY - 10, 20, 5); c.set_source_rgba(.75, .3, .2, .6); c.fill()
    c.move_to(TX - 20, TY - 10); c.line_to(TX + 20, TY - 50); c.set_source_rgb(*hexc('#B0BEC5')); c.set_line_width(6); c.stroke()
def tray(x, y, n):
    ellipse(c, x, y, 150, 26); fs('#CFD8DC', 6)
    items = ['🍰', '🍪', '🧁', '🍫', '🍩']
    for i, it in enumerate(items[:n]):
        sticker(c, it, x - 100 + i * 50, y - 30 - (i % 2) * 12, 62)
def back(t, G, A): xmas_tree(560)
def front_(t):
    front_capture(t); table()
def props_(t, G, A):
    del HAND_LOG[:]
    if t >= TRAY():
        u = ease_out_back(seg(t, TRAY(), TRAY() + .6), 1.2)
        x = 2300 - (2300 - 1370) * u
        tray(x, 560, 5 if t < GRAB() else 4)
        if t < TRAY() + .7: text(c, 'DOLCETTI!', x - 120, 440, 70, '#FFFFFF', '#EC407A', 7)
    if t >= GRAB():
        ph = hand(PH, 'R') or hand(PH, 'L')
        if ph: sticker(c, '🍰', ph[0], ph[1] - 30, 70)
    if t >= m('G1') - .1:
        # cronometro: 3 secondi!
        k = ease_out_back(seg(t, m('G1') - .1, m('G1') + .2), 1.5)
        ellipse(c, 900, 420, 62 * k + 1, 62 * k + 1); fs('#FFFFFF', 7)
        text(c, '3"', 900, 435, 70 * k + 1, '#E53935', '#FFFFFF', 0)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.9, smile=.2, lid=.5, brows=BROWS['raised'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['st'].update(look=.9, smile=.5, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_p1(G, A, t):
    A['st'].update(lid=.2, smile=.6, brows=BROWS['raised'], armL=ADULT['shrug']['L'], armR=ADULT['shrug']['R'])
def p_tray(G, A, t):
    A['st'].update(look=.9, lid=0, smile=.8, brows=BROWS['raised'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'], shockface=t < TRAY() + .5)
    G['st'].update(look=.9, smile=.3, brows=BROWS['puzzled'])
def p_p2(G, A, t):
    A['st'].update(shockface=False, look=.3, smile=1, lid=.2, brows=BROWS['raised'], armR=HOLD_R if t >= GRAB() else ADULT['rest']['R'])
def p_g1(G, A, t):
    A['st'].update(look=-.9, smile=.5, armR=HOLD_R)
    G['st'].update(look=.9, smile=1, lid=.2, brows=BROWS['raised'], armR=G2['explain']['R'])
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'P2', 'G1'], spk=['papa', 'papa', 'gigi'], punch='G1', props=props_,
            poses=[('j96_in', p_in), ('P1', p_p1), ('tray', p_tray), ('P2', p_p2), ('G1', p_g1)],
            cam=[('j96_in', (1.0, 920, 540)), (lambda: m('tray') - .05, (1.0, 1050, 540)), (lambda: m('G1') - .05, (1.0, 920, 540))],
            burst=(880, 290, 'RECORD!', '#EC407A'))
SEQ = [('mark','j96'),('mark','j96_in'),('pause',0.4),
 ('line','papa',"Basta! Non mangio più niente fino a Capodanno!",'P1'),('pause',0.3),('mark','tray'),('sfx','whistle',0.0),('pause',1.2),
 ('line','papa',"Ehm... a partire da domani!",'P2'),('pause',0.4),
 ('line','gigi',"Papà, hai resistito tre secondi! Nuovo record!",'G1'),('sfx','rimshot',0.25),('pause',2.2),('mark','j96_end'),('pause',1.1)]
