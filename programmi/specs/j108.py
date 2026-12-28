# Gli avanzi: papà apre il frigo -> valanga di contenitori di avanzi -> "Ancora?! è il trenta dicembre!"
# -> Gigi: "la mamma dice che bastano fino a Pasqua!" -> l'ultimo avanzo (un panettone) gli cade in testa
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1120, 600
FX, FW, FH = 1420, 230, 640
def OPEN(): return m('open')
def LAST(): return m('G2_end') + .35
BOX = [('#FFB74D', 'LASAGNA'), ('#81C784', 'VERDURE'), ('#E57373', 'SUGO'), ('#64B5F6', 'BRODO'), ('#FFF176', 'PURÈ'), ('#BA68C8', 'DOLCI'), ('#A1887F', 'ARROSTO'), ('#4DB6AC', 'PESCE')]
def box(x, y, i, rot=0, s=1.0):
    col, lab = BOX[i % len(BOX)]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -55, -34, 110, 68, 10); fs(col, 5)
    rrect(c, -60, -42, 120, 16, 6); fs('#ECEFF1', 4)
    text(c, lab, 0, 14, 18, '#263238', col, 0)
    c.restore()
def fridge(t):
    x0, y0 = FX - FW / 2, FL - FH
    rrect(c, x0, y0, FW, FH, 18); fs('#ECEFF1', 7)
    if t < OPEN():
        rrect(c, x0 + 8, y0 + 8, FW - 16, FH * .33, 12); fs('#F5F5F5', 4)
        rrect(c, x0 + 8, y0 + FH * .35, FW - 16, FH * .62, 12); fs('#F5F5F5', 4)
        rrect(c, x0 + 22, y0 + FH * .4, 14, 110, 6); fs('#90A4AE', 3)
        # calamita e bigliettino
        rrect(c, x0 + 80, y0 + FH * .45, 110, 80, 4); fs('#FFF59D', 3)
        text(c, 'AVANZI', x0 + 135, y0 + FH * .45 + 50, 22, '#C62828', '#FFF59D', 0)
        return
    # interno
    rrect(c, x0 + 10, y0 + 10, FW - 20, FH - 20, 12); fs('#B3E5FC', 4)
    for k in range(1, 4):
        c.move_to(x0 + 12, y0 + FH * k / 4); c.line_to(x0 + FW - 12, y0 + FH * k / 4); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke()
    v = t - OPEN()
    if v > 1.2:   # dentro resta ancora pieno
        for k in range(6): box(x0 + 60 + (k % 2) * 110, y0 + 90 + (k // 2) * 160, k + 3, 0, .85)
    # sportello aperto (a destra)
    c.move_to(x0 + FW, y0); c.line_to(x0 + FW + 70, y0 + 40); c.line_to(x0 + FW + 70, FL - 40); c.line_to(x0 + FW, FL); c.close_path(); fs('#E0E0E0', 6)
def avalanche(t):
    if t < OPEN(): return
    v = t - OPEN()
    for i in range(14):
        d = i * .05
        if v < d: continue
        w = v - d
        sx, sy = FX - 40 + (i % 3) * 40, FL - FH + 120 + (i % 4) * 110
        tx = AX + 160 - (i % 5) * 70; ty = FL - 40 - (i // 5) * 62
        u = min(1, w / .55)
        x = sx + (tx - sx) * u; y = sy + (ty - sy) * u * u - 140 * math.sin(math.pi * u)
        box(x, y, i, (1 - u) * (i % 3 - 1) * 2 + (i % 2) * .2)
def panettone(t, hx, top):
    if t < LAST(): return
    u = seg(t, LAST(), LAST() + .45)
    y = FL - FH - 20 + (top - (FL - FH - 20)) * u * u
    x = FX - 60 + (hx - FX + 60) * u
    c.save(); c.translate(x, y if u < 1 else top)
    c.move_to(-70, 0); c.line_to(-60, -90); c.curve_to(-60, -150, 60, -150, 60, -90); c.line_to(70, 0); c.close_path(); fs('#D4A056', 6)
    rrect(c, -74, -40, 148, 44, 8); fs('#1565C0', 5)
    for (a, b) in ((-30, -100), (10, -120), (35, -90)): ellipse(c, a, b, 9, 7); fs('#6D4C41', 2)
    c.restore()
def back(t, G, A):
    xmas_tree(380)
    fridge(t)
def front_(t):
    front_capture(t)
    avalanche(t)
def props_(t, G, A):
    del HAND_LOG[:]
    S = A['S']; hx, hy = head_of('papa', A['x'], S)
    if OPEN() <= t < OPEN() + .8:
        text(c, 'CRASH!', FX - 120, FL - FH - 40, 100 * ease_out_back(seg(t, OPEN(), OPEN() + .25), 1.6) + 1, '#FFFFFF', '#E65100', 9)
    panettone(t, hx, hy - 215 * S)
    if LAST() + .45 <= t < LAST() + 1.3:
        text(c, 'BONK!', hx - 170, hy - 300 * S, 90 * ease_out_back(seg(t, LAST() + .45, LAST() + .7), 1.6) + 1, '#FFFFFF', '#E53935', 8)
        for j in range(3):
            a = t * 7 + j * 2.1
            sticker(c, '⭐', hx + 150 * math.cos(a), hy - 280 * S + 40 * math.sin(a), 44)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['jy'] = 0; A['st']['lean'] = .03 * math.sin(t * 3)
    A['st'].update(look=.9, smile=1, lid=.2, brows=BROWS['raised'], armL=ADULT['rest']['L'], armR=ADULT['explain']['R'], walk=t < 1.2, walkamp=.6)
    A['x'] = AX - 120 + 120 * ease_io(seg(t, 0, 1.2))
    G['st'].update(look=.9, smile=.6, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_open(G, A, t):
    A['st']['walk'] = False
    u = seg(t, OPEN(), OPEN() + .35)
    A['jy'] = 30 * math.sin(math.pi * u)
    A['st']['lean'] = -.18 * math.sin(math.pi * seg(t, OPEN(), OPEN() + 1.0))
    A['st'].update(look=.9, smile=-.5, lid=0, brows=BROWS['shock'], shockface=t < OPEN() + 1.3, armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    G['jy'] = 30 * math.sin(math.pi * seg(t, OPEN() + .1, OPEN() + .5))
    G['st'].update(shockface=t < OPEN() + .7, look=.9, armL=G2['shock']['L'], armR=G2['shock']['R'])
    if t > OPEN() + .8:
        G['st'].update(shockface=False, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_g1(G, A, t):
    A['jy'] = 0; A['st']['lean'] = .03 * math.sin(t * 3)
    A['st'].update(shockface=False, look=-.9, smile=-.4, lid=.3, brows=BROWS['worried'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['jy'] = 6 * abs(math.sin(t * 7))
    G['st'].update(look=.9, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
def p_p2(G, A, t):
    A['st'].update(look=-.9, smile=-.6, brows=BROWS['angry'], armL=ADULT['shrug']['L'], armR=ADULT['shrug']['R'])
    A['jy'] = 8 * abs(math.sin(t * 8)); A['st']['lean'] = -.05
    G['jy'] = 0; G['st'].update(look=.9, smile=.6, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_g2(G, A, t):
    A['jy'] = 0; A['st']['lean'] = .02
    A['st'].update(look=-.9, smile=-.4, lid=.3, brows=BROWS['worried'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['jy'] = 6 * abs(math.sin(t * 7))
    G['st'].update(look=.9, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
    if t >= LAST() + .45:
        A['jy'] = -22 * math.sin(math.pi * seg(t, LAST() + .45, LAST() + .75))
        dk = math.exp(-(t - LAST() - .45) * 1.5)
        A['st']['lean'] = .1 * math.sin((t - LAST()) * 9) * dk
        A['st'].update(shockface=t < LAST() + 1.0, smile=-.6, lid=.6)
        G['st'].update(laugh=1 if t > LAST() + .7 else 0, smile=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
        if t > LAST() + .7: G['jy'] = 14 * abs(math.sin(t * 9))
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'G1', 'P2', 'G2'], spk=['papa', 'gigi', 'papa', 'gigi'], punch='G2', props=props_,
            poses=[('j108_in', p_in), ('open', p_open), ('G1', p_g1), ('P2', p_p2), ('G2', p_g2)],
            cam=[('j108_in', (.8, 1200, 560)), (lambda: m('P1') - .05, (.8, 1200, 560)), (lambda: m('open') - .05, (.8, 1220, 560)),
                 (lambda: m('G1') - .05, (.75, 900, 560)), (lambda: m('P2') - .05, (.8, 1150, 560)), (lambda: m('G2') - .05, (.72, 980, 560)),
                 (lambda: m('G2_end') + .1, (.72, 1080, 560))],
            burst=(880, 290, 'FINO A PASQUA!', '#E65100'))
SEQ = [('mark','j108'),('mark','j108_in'),('pause',0.3),
 ('line','papa',"Che fame! Vediamo cosa c'è in frigo...",'P1'),('pause',0.2),('mark','open'),('pause',1.6),
 ('line','gigi',"Papà, sono gli avanzi di Natale!",'G1'),('pause',0.3),
 ('line','papa',"Ancora?! Ma è il trenta dicembre!",'P2'),('pause',0.3),
 ('line','gigi',"E la mamma dice che bastano fino a Pasqua!",'G2'),('pause',2.8),('mark','j108_end'),('pause',1.0)]
