# I biscotti di Babbo Natale: papà "non so niente!" con le briciole sui baffi
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1180, 640
TX, TY = 880, FL - 200
def table():
    rrect(c, TX - 120, TY, 240, 28, 8); fs('#A1887F', 5)
    rrect(c, TX - 12, TY + 26, 24, FL - TY - 26, 5); fs('#8D6E63', 4)
    ellipse(c, TX - 40, TY - 6, 70, 13); fs('#FFFFFF', 4)
    for k in range(7): ellipse(c, TX - 70 + k * 10, TY - 9 - (k % 2) * 3, 4, 3); c.set_source_rgb(*hexc('#C68642')); c.fill()
    # bicchiere di latte vuoto
    c.move_to(TX + 50, TY - 90); c.line_to(TX + 90, TY - 90); c.line_to(TX + 85, TY - 4); c.line_to(TX + 55, TY - 4); c.close_path(); fs('#E3F2FD', 4)
    c.rectangle(TX + 56, TY - 22, 28, 16); c.set_source_rgb(1, 1, 1); c.fill()
    # bigliettino
    rrect(c, TX - 100, TY - 70, 70, 50, 5); fs('#FFFDE7', 3)
    text(c, 'X BABBO', TX - 65, TY - 42, 15, '#C62828', '#FFFDE7', 0)
def bg_(t):
    bg_salotto2(t, 0)
    c.rectangle(0, 0, W, H); c.set_source_rgba(.05, .05, .25, .35); c.fill()   # è sera
def back(t, G, A): xmas_tree(560)
def front_(t):
    front_capture(t); table()
def crumbs(A, t):
    S = A['S']; hx, hy = head_of('papa', A['x'], S)
    for k in range(14):
        dx = (-70 + (k * 37) % 120) * S; dy = (55 + (k * 23) % 40) * S
        ellipse(c, hx + dx - 20 * S, hy + dy, 6, 5); c.set_source_rgb(*hexc('#D99A4E')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.5); c.stroke()
def props_(t, G, A):
    del HAND_LOG[:]
    crumbs(A, t)
    if t >= m('G2_end'):
        # un biscotto cade dalla tasca di papà
        u = seg(t, m('G2_end'), m('G2_end') + .5)
        sticker(c, '🍪', A['x'] + 70, 700 + 330 * u * u, 60, u * 4)
    if m('G2') <= t < m('G2') + .9:
        S = A['S']; hx, hy = head_of('papa', A['x'], S)
        c.arc(hx - 15 * S, hy + 70 * S, 110 * S, 0, 2 * math.pi); c.set_source_rgb(*hexc('#E53935')); c.set_line_width(8); c.stroke()
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.9, smile=.4, brows=BROWS['raised'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['st'].update(look=.9, smile=-.3, brows=BROWS['angry'], armL=G2['rest']['L'], armR=G2['explain']['R'])
def p_p1(G, A, t):
    A['st'].update(look=-.3, smile=.7, lid=.3, brows=BROWS['raised'], armL=ADULT['shrug']['L'], armR=ADULT['shrug']['R'])
    G['st'].update(armR=G2['rest']['R'], brows=BROWS['puzzled'])
def p_g2(G, A, t):
    A['st'].update(look=-.9, smile=-.3, lid=0, brows=BROWS['shock'], shockface=t >= m('G2_end'), armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['st'].update(smile=.9, lid=.2, brows=BROWS['raised'], armR=G2['explain']['R'])
SPEC = dict(bg=bg_, back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['G1', 'P1', 'G2'], spk=['gigi', 'papa', 'gigi'], punch='G2', props=props_,
            poses=[('j98_in', p_in), ('P1', p_p1), ('G2', p_g2)],
            cam=[('j98_in', (1.0, 920, 540)), (lambda: m('P1') - .05, (1.5, 1140, 360)), (lambda: m('G2') - .05, (1.0, 920, 540))],
            burst=(880, 290, 'BECCATO!', '#C68642'))
SEQ = [('mark','j98'),('mark','j98_in'),('pause',0.4),
 ('line','gigi',"Chi ha mangiato i biscotti di Babbo Natale?",'G1'),('pause',0.3),
 ('line','papa',"Io? Non so niente!",'P1'),('pause',0.6),
 ('line','gigi',"Allora Babbo Natale ti ha lasciato le briciole sui baffi!",'G2'),('sfx','rimshot',0.25),('pause',2.2),('mark','j98_end'),('pause',1.1)]
