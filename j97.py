# La videochiamata con la nonna: papà col telefono attaccato alla faccia -> la nonna vede solo il naso
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1180, 640
HOLD_PH = ((-130, Y - 500), (-60, Y - 640), -1.4, 'open', -1, .5, .2)
def SHOW(): return m('show')
def phone(x, y, s=1.0):
    rrect(c, x - 45 * s, y - 80 * s, 90 * s, 160 * s, 14); fs('#263238', 5)
    rrect(c, x - 36 * s, y - 66 * s, 72 * s, 130 * s, 6); c.set_source_rgb(*hexc('#81D4FA')); c.fill()
def nonna_screen(t):
    # inserto: cosa vede la nonna sul telefono
    k = ease_out_back(seg(t, SHOW(), SHOW() + .35), 1.3) * (1 - ease_io(seg(t, m('G1_end') + .1, m('G1_end') + .4)))
    if k <= .01: return
    x, y = 960, 470
    c.save(); c.translate(x, y); c.scale(k, k)
    rrect(c, -200, -330, 400, 660, 40); fs('#263238', 8)
    rrect(c, -175, -295, 350, 590, 16); c.set_source_rgb(*hexc('#F5C99B')); c.fill()
    # nasone di papà in primissimo piano
    ellipse(c, 0, -10, 150, 165); fs('#E8A87C', 8)
    ellipse(c, -55, 70, 34, 26); c.set_source_rgb(*hexc('#4E342E')); c.fill()
    ellipse(c, 55, 70, 34, 26); c.set_source_rgb(*hexc('#4E342E')); c.fill()
    ellipse(c, -50, -80, 40, 24); c.set_source_rgba(1, 1, 1, .5); c.fill()
    c.move_to(-175, 200); c.curve_to(-80, 150, 80, 150, 175, 200); c.line_to(175, 295); c.line_to(-175, 295); c.close_path(); fs('#5D4037', 0)
    # la nonna piccola nell'angolo
    rrect(c, 60, -280, 100, 130, 10); fs('#FFFFFF', 4)
    sticker(c, '👵', 110, -215, 80)
    c.restore()
def back(t, G, A): xmas_tree(560)
def props_(t, G, A):
    del HAND_LOG[:]
    ph = hand(PH, 'L')
    if ph: phone(ph[0] - 10, ph[1] - 40, 1.0)
    nonna_screen(t)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.6, smile=1, brows=BROWS['raised'], armL=HOLD_PH, armR=ADULT['explain']['R'])
    G['st'].update(look=.9, smile=.5, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_show(G, A, t):
    G['st'].update(smile=.9, lid=.2, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
def p_g1(G, A, t):
    A['st'].update(look=-.9, smile=.2, brows=BROWS['puzzled'], armR=ADULT['rest']['R'])
    G['st'].update(smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'G1'], spk=['papa', 'gigi'], punch='G1', props=props_,
            poses=[('j97_in', p_in), ('show', p_show), ('G1', p_g1)],
            cam=[('j97_in', (1.0, 920, 540)), (lambda: m('P1') + .05, (1.35, 1080, 420)), (lambda: m('show') - .05, (1.0, 960, 520)), (lambda: m('G1') - .05, (1.0, 920, 540))],
            burst=(880, 290, 'NASONE!', '#E8A87C'))
SEQ = [('mark','j97'),('mark','j97_in'),('pause',0.4),
 ('line','papa',"Nonna! Mi vedi bene? Mi senti?",'P1'),('pause',0.2),('mark','show'),('sfx','swipe',0.0),('pause',1.5),
 ('line','gigi',"Papà, la nonna chiede perché il tuo naso è diventato così grande!",'G1'),('sfx','rimshot',0.25),('pause',2.2),('mark','j97_end'),('pause',1.1)]
