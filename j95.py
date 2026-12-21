# Le lucine sul balcone: papà accende -> si spegne tutto il quartiere, restano accese solo le sue lucine
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1180, 650
def ON(): return m('on')
BLD = [(150, 520, 300), (470, 380, 260), (760, 470, 240), (1030, 330, 280), (1340, 450, 250), (1620, 360, 300)]
def bg_(t):
    c.set_source_rgb(*hexc('#1A237E')); c.paint()
    for (sx, sy) in ((300, 120), (700, 80), (1200, 140), (1500, 90), (950, 200), (1750, 170)):
        sticker(c, '✨', sx, sy, 30)
    ellipse(c, 1450, 180, 60, 60); c.set_source_rgb(*hexc('#FFF9C4')); c.fill()
    dark = t >= ON()
    for i, (bx, top, bw) in enumerate(BLD):
        c.rectangle(bx - bw / 2, top, bw, FL - top); fs('#283593' if i % 2 else '#303F9F', 6)
        for r in range(int((FL - 200 - top) / 80)):
            for k in range(int(bw / 70)):
                wx = bx - bw / 2 + 25 + k * 70; wy = top + 30 + r * 80
                lit = ((i * 7 + r * 3 + k * 5) % 4) != 0
                c.rectangle(wx, wy, 36, 44)
                if lit and not dark: c.set_source_rgb(*hexc('#FFE082'))
                else: c.set_source_rgb(*hexc('#1A1F4D'))
                c.fill()
    # lampioni
    for lx in (420, 1500):
        c.rectangle(lx - 6, FL - 520, 12, 330); c.set_source_rgb(*hexc('#37474F')); c.fill()
        ellipse(c, lx, FL - 530, 26, 20); c.set_source_rgb(*hexc('#FFF59D' if not dark else '#455A64')); c.fill()
    # balcone: pavimento e ringhiera
    c.rectangle(0, FL - 190, W, 190 + 400); c.set_source_rgb(*hexc('#8D6E63')); c.fill()
def railing():
    y0 = FL - 150
    c.rectangle(0, y0 - 220, W, 18); fs('#ECEFF1', 5)
    for x in range(0, W, 70):
        c.rectangle(x, y0 - 210, 10, 220); c.set_source_rgb(*hexc('#ECEFF1')); c.fill()
def lights(t):
    # festone di lucine lungo la ringhiera e in alto
    cols = ['#FF5252', '#69F0AE', '#FFD740', '#40C4FF']
    for row, (y0, amp) in enumerate(((FL - 380, 40), (230, 60))):
        c.move_to(0, y0)
        for x in range(0, W + 40, 40): c.line_to(x, y0 + amp * math.sin(x / 160))
        c.set_source_rgb(*hexc('#1B5E20')); c.set_line_width(5); c.stroke()
        for j, x in enumerate(range(20, W, 80)):
            y = y0 + amp * math.sin(x / 160) + 14
            on = t >= ON() and ((int(t * 3) + j) % 3 != 0)
            col = cols[(j + row) % 4]
            if on:
                ellipse(c, x, y, 26, 26); c.set_source_rgba(*hexc(col), .35); c.fill()
            ellipse(c, x, y, 11, 15); c.set_source_rgb(*hexc(col if on else '#546E7A')); c.fill()
def back(t, G, A):
    railing()
def front_(t):
    front_capture(t)
    if t >= ON():
        # buio su tutto (tranne le lucine)
        u = seg(t, ON(), ON() + .15)
        c.save(); c.identity_matrix(); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, .05, .55 * u); c.fill(); c.restore()
    lights(t)
def props_(t, G, A):
    del HAND_LOG[:]
    ph = hand(PH, 'L')
    if ph and t < ON() + .3:
        rrect(c, ph[0] - 30, ph[1] - 20, 40, 30, 6); fs('#ECEFF1', 4)
        c.move_to(ph[0] - 30, ph[1] - 10); c.line_to(ph[0] - 50, ph[1] - 10); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if ON() <= t < ON() + .6:
        k = ease_out_back(seg(t, ON(), ON() + .2), 1.6)
        text(c, 'CLICK!', 1020, 520, 90 * k + 1, '#FFFFFF', '#F57F17', 8)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.9, smile=.9, brows=BROWS['raised'], armL=ADULT['explain']['L'], armR=ADULT['rest']['R'])
    G['st'].update(look=.9, smile=.8, brows=BROWS['raised'], armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
def p_on(G, A, t):
    A['st'].update(look=-.2, smile=-.2, brows=BROWS['shock'], shockface=t < ON() + 1.0, armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    G['st'].update(look=.2, smile=0, brows=BROWS['shock'], shockface=t < ON() + 1.0, armL=G2['shock']['L'], armR=G2['shock']['R'])
def p_g1(G, A, t):
    A['st'].update(shockface=False, look=-.9, smile=-.1, brows=BROWS['puzzled'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['st'].update(shockface=False, look=.9, smile=.9, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
SPEC = dict(bg=bg_, back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'G1'], spk=['papa', 'gigi'], punch='G1', props=props_,
            poses=[('j95_in', p_in), ('on', p_on), ('G1', p_g1)],
            cam=[('j95_in', (1.0, 920, 560)), (lambda: m('on') - .05, (.8, 960, 520)), (lambda: m('on') + 1.6, (1.0, 920, 560))],
            burst=(880, 290, 'BLACKOUT!', '#F57F17'))
SEQ = [('mark','j95'),('mark','j95_in'),('pause',0.4),
 ('line','papa',"Pronti? Accendo le lucine di Natale!",'P1'),('pause',0.2),('mark','on'),('sfx','slam',0.0),('pause',1.8),
 ('line','gigi',"Papà, adesso le tue lucine le vede tutta la città!",'G1'),('sfx','rimshot',0.25),('pause',2.2),('mark','j95_end'),('pause',1.1)]
