# Il maglione della nonna: enorme -> Gigi spunta dal collo: "è per un mostro a due teste!"
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1120, 640
def WEAR(): return m('wear')
def POP(): return m('pop')
def sweater_body(x, top, S, k):
    # maglione enorme: dalle spalle alle ginocchia, maniche lunghissime
    w = 230 * S * k; h = 560 * S * k
    c.move_to(x - w * .55, top); c.line_to(x + w * .55, top)
    c.line_to(x + w, top + 60 * S); c.line_to(x + w * 1.05, top + h); c.line_to(x - w * 1.05, top + h); c.line_to(x - w, top + 60 * S); c.close_path()
    fs('#C62828', 7)
    for sd in (-1, 1):   # maniche che pendono
        c.move_to(x + sd * w, top + 60 * S); c.line_to(x + sd * (w + 120 * S), top + 380 * S * k); c.line_to(x + sd * (w + 50 * S), top + 420 * S * k); c.line_to(x + sd * w * .95, top + 200 * S); c.close_path(); fs('#C62828', 7)
        rrect(c, x + sd * (w + 85 * S) - 40 * S, top + 390 * S * k, 80 * S, 34 * S, 8); fs('#FFFFFF', 4)
    rrect(c, x - w * 1.05, top + h - 40 * S, w * 2.1, 40 * S, 8); fs('#FFFFFF', 5)
    for j in range(7):   # fascia con fiocchi di neve
        sticker(c, '❄️', x - w * .8 + j * w * .27, top + h * .45, 34)
    sticker(c, '🦌', x, top + h * .72, 90)
    c.move_to(x - w * .55, top); c.curve_to(x - w * .3, top + 30 * S, x + w * .3, top + 30 * S, x + w * .55, top); c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.stroke()
def folded(x, y):
    rrect(c, x - 110, y - 70, 220, 140, 14); fs('#C62828', 6)
    sticker(c, '🦌', x, y, 70)
    for j in range(4): sticker(c, '❄️', x - 75 + j * 50, y - 45, 26)
def back(t, G, A):
    xmas_tree(560)
    if t >= WEAR():   # le braccia restano dentro il maglione
        A['st'].update(armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
        if t >= POP(): G['st'].update(armL=G2['rest']['L'], armR=G2['rest']['R'])
def props_(t, G, A):
    del HAND_LOG[:]
    S = A['S']; hx, hy = head_of('papa', A['x'], S)
    if t < WEAR():
        ph = hand(PH, 'L')
        if ph: folded(ph[0] - 40, ph[1] - 40)
    else:
        k = ease_out_back(seg(t, WEAR(), WEAR() + .35), 1.4)
        cx = A['x'] + (135 * S * ease_out_back(seg(t, POP(), POP() + .3), 1.5) if t >= POP() else 0)
        sweater_body(cx, hy + 120 * S, S, k * (1.25 if t >= POP() else 1))
        if t < WEAR() + .4:
            text(c, 'FLOP!', A['x'] + 150, hy - 120, 80, '#FFFFFF', '#C62828', 8)
    if POP() <= t < POP() + .5:
        text(c, 'POP!', A['x'] - 150, hy - 150, 90 * ease_out_back(seg(t, POP(), POP() + .2), 1.6) + 1, '#FFFFFF', '#1E88E5', 8)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.9, smile=.8, brows=BROWS['raised'], armL=ADULT['explain']['L'], armR=ADULT['rest']['R'])
    G['st'].update(look=.9, smile=.6, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_wear(G, A, t):
    A['st'].update(smile=.3, brows=BROWS['puzzled'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'], look=-.4)
    G['st'].update(smile=1, lid=.2, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
def p_pop(G, A, t):
    # Gigi entra nel maglione: la sua testa spunta dal collo, accanto a quella di papà
    S = A['S']; A['x'] = AX - 60
    hx, hy = head_of('papa', A['x'], S)
    gx = A['x'] + 270 * S
    G['x'] = gx
    gx0, gy0 = head_of('gigi', gx, G['S'])
    u = ease_out_back(seg(t, POP(), POP() + .3), 1.5)
    G['jy'] = (gy0 - (hy + 15 * S)) * u
    G['st'].update(look=-.4, smile=1, lid=.1, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
    A['st'].update(look=.6, smile=-.2, brows=BROWS['shock'], shockface=t < POP() + .8)
def p_g1(G, A, t):
    p_pop(G, A, t)
    A['st'].update(shockface=False, smile=-.1, brows=BROWS['puzzled'], look=.6)
    G['st'].update(smile=1, lid=.2)
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'P2', 'G1'], spk=['papa', 'papa', 'gigi'], punch='G1', props=props_,
            poses=[('j94_in', p_in), ('wear', p_wear), ('pop', p_pop), ('G1', p_g1)],
            cam=[('j94_in', (1.0, 900, 540)), (lambda: m('wear') - .05, (1.0, 980, 540)), (lambda: m('pop') - .05, (1.1, 1100, 520)), (lambda: m('G1') - .05, (1.05, 1100, 520)), (lambda: m('G1_end') + .05, (1.0, 1060, 540))],
            burst=(880, 290, 'DUE TESTE!', '#C62828'))
SEQ = [('mark','j94'),('mark','j94_in'),('pause',0.4),
 ('line','papa',"Il maglione della nonna! Vediamo come mi sta...",'P1'),('pause',0.2),('mark','wear'),('sfx','swipe',0.0),('pause',0.9),
 ('line','papa',"Mmh... forse è un po' largo.",'P2'),('pause',0.3),('mark','pop'),('sfx','boing',0.05),('pause',0.9),
 ('line','gigi',"Papà, la nonna l'ha fatto giusto: è per un mostro a due teste!",'G1'),('sfx','rimshot',0.25),('pause',2.2),('mark','j94_end'),('pause',1.1)]
