# Il presepe: manca il bue -> Gigi ci mette un dinosauro. "Un dinosauro nel presepe?!" "Certo! Lui c'era prima di tutti!"
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1200, 640
TX, TY = 925, FL - 250
def DINO(): return m('dino')
def table():
    rrect(c, TX - 210, TY, 420, 34, 10); fs('#A1887F', 6)
    for sd in (-1, 1): rrect(c, TX + sd * 170 - 12, TY + 30, 24, FL - TY - 30, 6); fs('#8D6E63', 5)
    # muschio
    c.move_to(TX - 200, TY + 2)
    for k in range(21): c.line_to(TX - 200 + k * 20, TY - 8 - 8 * (k % 2))
    c.line_to(TX + 200, TY + 2); c.close_path(); fs('#7CB342', 4)
def capanna():
    x, y = TX, TY - 10
    for sd in (-1, 1): rrect(c, x + sd * 120 - 10, y - 200, 20, 200, 4); fs('#6D4C41', 4)
    c.rectangle(x - 120, y - 200, 240, 200); c.set_source_rgba(.36, .25, .2, .25); c.fill()
    c.move_to(x - 160, y - 190); c.line_to(x, y - 290); c.line_to(x + 160, y - 190); c.close_path(); fs('#8D6E63', 6)
    for k in range(5): c.move_to(x - 150 + k * 18, y - 196 - k * 2); c.line_to(x - 20 + k * 30, y - 270 + k * 12); c.set_source_rgba(.95, .85, .5, .6); c.set_line_width(4); c.stroke()
    sticker(c, '⭐', x, y - 330, 70, .05 * math.sin(T_[0] * 2))
    # paglia
    ellipse(c, x, y - 12, 60, 14); fs('#FFD54F', 4)
T_ = [0]
def back(t, G, A):
    T_[0] = t
def front_(t):
    front_capture(t)
    table(); capanna()
    sticker(c, '🫏', TX - 80, TY - 70, 95, 0)
    sticker(c, '🐑', TX - 170, TY - 40, 70, 0)
    sticker(c, '🐑', TX + 175, TY - 40, 64, 0)
    if t < DINO():
        # posto vuoto del bue
        c.set_dash([10, 8]); ellipse(c, TX + 80, TY - 60, 50, 44); c.set_source_rgba(.3, .3, .3, .5); c.set_line_width(4); c.stroke(); c.set_dash([])
        if t >= m('P1') + .6:
            text(c, '?', TX + 80, TY - 75, 70, '#FFFFFF', '#6D4C41', 6)
def props_(t, G, A):
    del HAND_LOG[:]
    if t >= DINO():
        k = ease_out_back(seg(t, DINO(), DINO() + .35), 1.7)
        sticker(c, '🦖', TX + 95, TY - 95 - 40 * (1 - k), 170 * k + 1, -.05)
        if t < DINO() + .6:
            text(c, 'ROAR!', TX + 160, TY - 330, 80 * k + 1, '#FFFFFF', '#43A047', 8)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.9, smile=.5, brows=BROWS['raised'], armL=ADULT['explain']['L'], armR=ADULT['rest']['R'])
    G['st'].update(look=.9, smile=.5, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_p1(G, A, t):
    A['st'].update(smile=.2, brows=BROWS['puzzled'], armL=ADULT['shrug']['L'], armR=ADULT['shrug']['R'])
    G['st'].update(smile=.8, lid=.2, brows=BROWS['raised'])
def p_dino(G, A, t):
    G['st'].update(smile=1, lid=0, armL=G2['rest']['L'], armR=G2['explain']['R'])
    A['st'].update(armL=ADULT['rest']['L'], armR=ADULT['rest']['R'], smile=.3)
def p_p2(G, A, t):
    A['st'].update(shockface=t < m('P2_end'), smile=-.3, brows=BROWS['shock'], armL=ADULT['shock']['L'], armR=ADULT['shock']['R'], look=-.9)
    G['st'].update(smile=.6, brows=BROWS['raised'])
def p_g1(G, A, t):
    A['st'].update(shockface=False, smile=-.1, brows=BROWS['puzzled'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['st'].update(smile=1, lid=.2, armL=G2['shrug']['L'], armR=G2['shrug']['R'])
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'P2', 'G1'], spk=['papa', 'papa', 'gigi'], punch='G1', props=props_,
            poses=[('j88_in', p_in), ('P1', p_p1), ('dino', p_dino), ('P2', p_p2), ('G1', p_g1)],
            cam=[('j88_in', (1.0, 920, 540)), (lambda: m('dino') - .05, (1.25, 940, 580)), (lambda: m('dino') + .9, (1.0, 920, 540)),
                 (lambda: m('G1') - .05, (1.05, 900, 540))],
            burst=(880, 290, 'DINO!', '#43A047'))
SEQ = [('mark','j88'),('mark','j88_in'),('pause',0.4),
 ('line','papa',"Gigi, nel presepe manca il bue! Che ci mettiamo?",'P1'),('pause',0.3),('mark','dino'),('sfx','boing',0.0),('pause',1.0),
 ('line','papa',"Un dinosauro nel presepe?!",'P2'),('pause',0.3),
 ('line','gigi',"Certo! Lui c'era prima di tutti!",'G1'),('sfx','rimshot',0.25),('pause',2.2),('mark','j88_end'),('pause',1.1)]
