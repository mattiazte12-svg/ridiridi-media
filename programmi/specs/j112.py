# Il puzzle da mille pezzi: papà mette l'ultimo pezzo, salta di gioia -> il tavolo trema e il puzzle esplode
# -> Gigi: "adesso sono di nuovo mille pezzi!" -> l'ultimo pezzo cade in bocca a papà: GULP!
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1200, 620
TX, TY, TW = 930, FL - 250, 330
def PLACE(): return m('P1_end') + .1
def JUMP(): return m('jump')
def BOOM(): return JUMP() + .45
def GULP(): return m('G1_end') + .35
COLS = ['#E53935', '#43A047', '#1E88E5', '#FDD835', '#8E24AA', '#FB8C00']
def piece(x, y, s, col, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -14, -14, 28, 28, 4); fs(col, 3); ellipse(c, 14, 0, 7, 7); fs(col, 0); ellipse(c, 0, -14, 7, 7); fs(col, 0)
    c.restore()
def table(t):
    sh = 6 * math.sin(t * 60) * math.exp(-(t - BOOM()) * 5) if t >= BOOM() else 0
    c.save(); c.translate(sh, 0)
    for d in (-TW / 2 + 20, TW / 2 - 30): rrect(c, TX + d, TY, 16, FL - TY, 4); fs('#6D4C41', 4)
    rrect(c, TX - TW / 2 - 10, TY - 20, TW + 20, 26, 6); fs('#8D6E63', 5)
    if t < BOOM():
        # il puzzle visto di sbieco
        c.move_to(TX - 150, TY - 22); c.line_to(TX + 150, TY - 22); c.line_to(TX + 120, TY - 70); c.line_to(TX - 120, TY - 70); c.close_path(); fs('#81D4FA', 4)
        c.move_to(TX - 40, TY - 68); c.line_to(TX - 90, TY - 24); c.line_to(TX + 10, TY - 24); c.close_path(); fs('#2E7D32', 0)
        ellipse(c, TX + 70, TY - 52, 16, 8); fs('#FDD835', 0)
        if t < PLACE() + .3:
            c.move_to(TX + 40, TY - 50); c.line_to(TX + 70, TY - 50); c.line_to(TX + 64, TY - 36); c.line_to(TX + 34, TY - 36); c.close_path(); fs('#263238', 0)
    c.restore()
def back(t, G, A):
    xmas_tree(360)
def front_(t):
    front_capture(t)
    table(t)
def props_(t, G, A):
    del HAND_LOG[:]
    S = A['S']; hx, hy = head_of('papa', A['x'], S, A.get('jy', 0))
    ph = hand(PH, 'L')
    if ph and t < PLACE() + .3:
        u = seg(t, PLACE() - .5, PLACE())
        piece(ph[0] + (TX + 52 - ph[0]) * u, ph[1] + (TY - 43 - ph[1]) * u, 1.1, '#E53935', 0)
    if PLACE() <= t < PLACE() + .6:
        text(c, 'CLIC!', TX + 60, TY - 160, 60, '#FFFFFF', '#1E88E5', 6)
    if t >= BOOM():
        v = t - BOOM()
        for j in range(60):
            a = (j * 2.39) % 6.28; sp = 300 + (j * 37) % 400
            x = TX + math.cos(a) * sp * v * 1.4; y = TY - 60 - abs(math.sin(a)) * sp * 1.6 * v + 900 * v * v
            if y > FL - 12: y = FL - 12
            piece(x, y, .9, COLS[j % 6], v * 8 + j)
        if v < .8: text(c, 'BOOM!', TX, TY - 280, 130 * ease_out_back(seg(t, BOOM(), BOOM() + .2), 1.7) + 1, '#FFFFFF', '#E53935', 10)
    if t >= GULP() - .6 and t < GULP():
        u = seg(t, GULP() - .6, GULP())
        piece(hx + 20, -40 + (hy + 70 * S + 40) * u * u, 1.1, '#E53935', t * 10)
    if GULP() <= t < GULP() + .9:
        text(c, 'GULP!', hx + 190, hy, 80, '#FFFFFF', '#8E24AA', 8)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['jy'] = 0; A['st']['lean'] = -.08 + .02 * math.sin(t * 3)
    A['st'].update(look=-.9, smile=1, lid=.1, brows=BROWS['raised'], armL=((-150, Y - 520), (-230, Y - 470), -1.4, 'fist', -1, .6, .1), armR=ADULT['rest']['R'])
    G['jy'] = 4 * abs(math.sin(t * 5))
    G['st'].update(look=.9, smile=.8, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_p2(G, A, t):
    A['jy'] = 6 * abs(math.sin(t * 8)); A['st']['lean'] = 0
    A['st'].update(look=-.9, smile=1, lid=0, brows=BROWS['raised'], armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    G['st'].update(look=.9, smile=1, brows=BROWS['raised'], armL=G2['shock']['L'], armR=G2['shock']['R'])
def p_jump(G, A, t):
    u = seg(t, JUMP(), BOOM())
    A['jy'] = 160 * math.sin(math.pi * u)
    A['st'].update(look=-.9, smile=1, armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    if t >= BOOM():
        A['jy'] = 0
        A['st'].update(shockface=t < BOOM() + 1.4, smile=-.6, brows=BROWS['shock'])
        A['st']['lean'] = .1 * math.sin((t - BOOM()) * 9) * math.exp(-(t - BOOM()) * 2)
        G['jy'] = 30 * math.sin(math.pi * seg(t, BOOM(), BOOM() + .4))
        G['st'].update(shockface=t < BOOM() + .8, look=.9, armL=G2['shock']['L'], armR=G2['shock']['R'])
def p_g1(G, A, t):
    A['jy'] = 0; A['st']['lean'] = 0
    A['st'].update(shockface=False, look=-.9, smile=-.6, lid=.1, brows=BROWS['worried'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['jy'] = 6 * abs(math.sin(t * 7))
    G['st'].update(shockface=False, look=.9, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
    if t >= GULP() - .6:
        A['st'].update(shockface=t < GULP(), look=0, brows=BROWS['shock'])
    if t >= GULP():
        A['st'].update(shockface=False, smile=-.3, lid=.7 if t < GULP() + .5 else .3, brows=BROWS['worried'])
        A['jy'] = 14 * math.sin(math.pi * seg(t, GULP(), GULP() + .3))
        G['st'].update(laugh=1 if t > GULP() + .3 else 0, smile=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
        if t > GULP() + .3: G['jy'] = 14 * abs(math.sin(t * 9))
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'P2', 'G1'], spk=['papa', 'papa', 'gigi'], punch='G1', props=props_,
            poses=[('j112_in', p_in), ('P2', p_p2), ('jump', p_jump), ('G1', p_g1)],
            cam=[('j112_in', (.8, 1060, 560)), (lambda: m('P1') - .05, (.8, 1060, 560)), (lambda: m('P2') - .05, (.8, 1060, 560)),
                 (lambda: m('jump') - .05, (.72, 980, 540)), (lambda: m('G1') - .05, (.72, 900, 560)), (lambda: m('G1_end') + .1, (.75, 1060, 540))],
            burst=(880, 290, 'MILLE PEZZI!', '#1E88E5'))
SEQ = [('mark','j112'),('mark','j112_in'),('pause',0.3),
 ('line','papa',"Tre giorni di lavoro... manca solo l'ultimo pezzo!",'P1'),('pause',0.7),
 ('line','papa',"Ecco! Finito!",'P2'),('pause',0.1),('mark','jump'),('pause',2.0),
 ('line','gigi',"Papà... adesso sono di nuovo mille pezzi!",'G1'),('pause',2.8),('mark','j112_end'),('pause',1.0)]
