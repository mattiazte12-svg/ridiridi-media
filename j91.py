# L'albero: papà mette l'ultima pallina "l'albero è perfetto!" -> l'albero gli crolla addosso -> "adesso sì che sei addobbato bene!"
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1240, 600
TRX = 960            # base dell'albero
HOLD_L = ((-160, Y - 560), (-200, Y - 700), -1.8, 'open', -1, .6, .1)
def FALL(): return m('fall')
def LAND(): return m('fall') + .55
BALLS = [(-60, -120, '#E53935'), (70, -200, '#FFD54F'), (-90, -280, '#42A5F5'), (40, -360, '#EC407A'), (-30, -450, '#AB47BC'), (90, -110, '#42A5F5'), (0, -230, '#FFFFFF')]
def tree_shape(t, k_last):
    # albero alto, origine alla base (0,0), punta a -600
    for i, (w, y0, y1) in enumerate(((210, -40, -300), (170, -230, -470), (120, -400, -600))):
        c.move_to(0, y1); c.line_to(-w, y0); c.curve_to(-w / 2, y0 + 18, w / 2, y0 + 18, w, y0); c.close_path(); fs('#2E7D32', 6)
    c.move_to(-180, -90); c.curve_to(-60, -40, 80, -170, 170, -120); c.set_source_rgb(*hexc('#FFD54F')); c.set_line_width(8); c.stroke()
    c.move_to(-140, -300); c.curve_to(-40, -250, 60, -360, 130, -320); c.set_source_rgb(*hexc('#FFD54F')); c.set_line_width(8); c.stroke()
    for (dx, dy, col) in BALLS:
        ellipse(c, dx, dy, 16, 16); fs(col, 4)
    if k_last > 0:
        ellipse(c, 55, -470, 16 * k_last, 16 * k_last); fs('#FF7043', 4)
    sticker(c, '⭐', 0, -630, 80)
def tree(t):
    if t >= LAND(): return
    a = 0.0
    if t >= FALL(): a = (math.pi / 2.15) * seg(t, FALL(), LAND()) ** 2
    c.save(); c.translate(TRX, FL - 60); c.rotate(a)
    rrect(c, -26, -50, 52, 50, 6); fs('#8D6E63', 5)
    tree_shape(t, 1 if t >= m('ball') else 0)
    c.restore()
    rrect(c, TRX - 70, FL - 70, 140, 70, 8); fs('#C62828', 6)   # vaso
def front_(t):
    front_capture(t)
    tree(t)
def back(t, G, A):
    if t >= LAND():
        # albero caduto a terra dietro a papà
        c.save(); c.translate(TRX + 40, FL - 40); c.rotate(math.pi / 2.15)
        tree_shape(t, 0); c.restore()
        rrect(c, TRX - 70, FL - 70, 140, 70, 8); fs('#C62828', 6)
def props_(t, G, A):
    del HAND_LOG[:]
    ph = hand(PH, 'L')
    if m('j91_in') <= t < m('ball') and ph:
        ellipse(c, ph[0] - 10, ph[1] - 30, 16, 16); fs('#FF7043', 4)
    if t >= LAND():
        hx, hy = head_of('papa', A['x'], A['S']); S = A['S']; x0 = A['x']
        # festoni avvolti intorno a papà
        for k, col in enumerate(('#FFD54F', '#E53935')):
            c.move_to(x0 - 150 * S, hy + (160 + 140 * k) * S)
            c.curve_to(x0 - 40 * S, hy + (240 + 140 * k) * S, x0 + 60 * S, hy + (120 + 140 * k) * S, x0 + 150 * S, hy + (210 + 140 * k) * S)
            c.set_source_rgb(*hexc(col)); c.set_line_width(20); c.stroke()
            for j in range(9):
                u = j / 8; bx = x0 - 150 * S + 300 * S * u
                by = hy + (160 + 140 * k) * S + 50 * S * math.sin(u * 3.1) + 20 * S * u
                c.move_to(bx, by - 10); c.line_to(bx + 8, by + 10); c.set_source_rgb(*hexc('#FFF59D' if k == 0 else '#FFCDD2')); c.set_line_width(4); c.stroke()
        # palline appese
        for i, (dx, dy, col) in enumerate(((-110, 330, '#42A5F5'), (100, 280, '#EC407A'), (-40, 470, '#AB47BC'), (130, 520, '#FFD54F'))):
            bx, by = x0 + dx * S, hy + dy * S
            c.move_to(bx, by - 30); c.line_to(bx, by - 14); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
            ellipse(c, bx, by, 22, 22); fs(col, 4)
        # lucine che lampeggiano
        for i in range(10):
            bx = x0 + (-160 + 34 * i) * S; by = hy + (120 + 30 * math.sin(i)) * S + (420 if i % 2 else 0) * S
            on = (int(t * 4) + i) % 2 == 0
            ellipse(c, bx, by, 11, 11); c.set_source_rgb(*hexc(['#FF5252', '#69F0AE', '#FFD740', '#40C4FF'][i % 4] if on else '#555555')); c.fill()
        # stella in testa
        k = ease_out_back(seg(t, LAND(), LAND() + .3), 1.6)
        sticker(c, '⭐', hx + 10, hy - 175 * S, 95 * k + 1, .25)
        if t < LAND() + .7:
            text(c, 'CRASH!', TRX + 60, FL - 640, 110 * ease_out_back(seg(t, LAND(), LAND() + .25), 1.6) + 1, '#FFFFFF', '#2E7D32', 9)
        if t < LAND() + 1.0:
            for i in range(10):
                a = i * .63; r = 40 + 360 * seg(t, LAND(), LAND() + 1.0)
                sticker(c, '✨', A['x'] + r * math.cos(a), FL - 300 + r * .6 * math.sin(a), 40)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.9, smile=.6, brows=BROWS['raised'], armL=HOLD_L, armR=ADULT['rest']['R'])
    A['jy'] = -10
    G['st'].update(look=.9, smile=.6, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_ball(G, A, t):
    A['st'].update(smile=1, lid=.3, armL=ADULT['shrug']['L'], armR=ADULT['shrug']['R'], look=-.4)
    A['jy'] = 0
def p_fall(G, A, t):
    A['st'].update(look=-.9, smile=-.5, shockface=True, brows=BROWS['shock'], armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    G['st'].update(shockface=True, brows=BROWS['shock'], armL=G2['shock']['L'], armR=G2['shock']['R'])
    if t >= LAND():
        A['jy'] = 30 * math.sin(math.pi * seg(t, LAND(), LAND() + .3))
        A['st'].update(shockface=False, smile=-.3, lid=.5, brows=BROWS['worried'] if 'worried' in BROWS else BROWS['puzzled'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
        G['st'].update(shockface=t < LAND() + .9)
def p_g1(G, A, t):
    A['jy'] = 0
    G['st'].update(shockface=False, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'G1'], spk=['papa', 'gigi'], punch='G1', props=props_,
            poses=[('j91_in', p_in), ('ball', p_ball), ('fall', p_fall), ('G1', p_g1)],
            cam=[('j91_in', (1.0, 930, 520)), (lambda: m('ball') - .05, (1.0, 960, 520)), (lambda: m('fall') - .05, (1.0, 960, 540)),
                 (lambda: LAND() + 1.2, (1.15, 1150, 540)), (lambda: m('G1') - .05, (1.0, 930, 540))],
            burst=(880, 290, 'ADDOBBATO!', '#2E7D32'))
SEQ = [('mark','j91'),('mark','j91_in'),('pause',0.4),
 ('line','papa',"Ecco l'ultima pallina... e l'albero è perfetto!",'P1'),('pause',0.1),('mark','ball'),('pause',0.9),('mark','fall'),('sfx','whistle',0.0),('sfx','slam',0.55),('pause',2.0),
 ('line','gigi',"Papà, adesso sì che sei addobbato bene!",'G1'),('sfx','rimshot',0.25),('pause',2.2),('mark','j91_end'),('pause',1.1)]
