# Babbo Natale gonfiabile: papà lo gonfia troppo -> BOOM -> cappello e barba finiscono su papà
# -> Gigi: "Papà, adesso il Babbo Natale sei tu!"
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1300, 620
SX = 980
def BOOM(): return m('boom')
def size(t):
    if t < m('P1'): return .55
    if t < m('G1'): return .55 + .45 * seg(t, m('P1'), m('P1_end'))
    if t < m('P2'): return 1.0 + .5 * seg(t, m('G1'), m('G1_end'))
    return 1.5 + .35 * seg(t, m('P2'), BOOM())
def santa(t):
    if t >= BOOM(): return
    k = size(t); wob = .04 * math.sin(t * 5) + (.05 * math.sin(t * 40) if t > m('P2') else 0)
    c.save(); c.translate(SX, FL - 10); c.rotate(wob); c.scale(k, k)
    ellipse(c, 0, -150, 150, 160); fs('#E53935', 7)                      # pancia
    c.rectangle(-150, -170, 300, 36); c.set_source_rgb(*hexc('#263238')); c.fill()
    rrect(c, -26, -176, 52, 48, 8); fs('#FFD54F', 5)
    ellipse(c, -150, -190, 40, 70); fs('#E53935', 6); ellipse(c, 150, -190, 40, 70); fs('#E53935', 6)
    ellipse(c, 0, -390, 110, 105); fs('#FFCC99', 7)                     # testa
    c.move_to(-100, -380); c.curve_to(-120, -260, 120, -260, 100, -380); c.curve_to(60, -330, -60, -330, -100, -380); c.close_path(); fs('#FFFFFF', 5)
    for d in (-40, 40): ellipse(c, d, -410, 13, 15); fs('#263238', 2)
    ellipse(c, 0, -375, 20, 16); fs('#EF9A9A', 3)
    c.move_to(-112, -440); c.curve_to(-80, -620, 80, -600, 130, -560); c.line_to(105, -440); c.close_path(); fs('#E53935', 6)
    rrect(c, -122, -470, 244, 44, 20); fs('#FFFFFF', 5); ellipse(c, 140, -560, 30, 30); fs('#FFFFFF', 5)
    c.restore()
def hat_beard(t):
    def hk(hy):
        if t < BOOM() + .7: return
        k = ease_out_back(seg(t, BOOM() + .7, BOOM() + .95), 1.6)
        c.save(); c.translate(0, hy); c.scale(k + .01, k + .01)
        c.move_to(-120, -150); c.curve_to(-90, -330, 70, -330, 150, -270); c.line_to(120, -150); c.close_path(); fs('#E53935', 6)
        rrect(c, -130, -180, 260, 46, 20); fs('#FFFFFF', 5); ellipse(c, 160, -270, 30, 30); fs('#FFFFFF', 5)
        c.restore()
        if t >= BOOM() + .95:
            kb = ease_out_back(seg(t, BOOM() + .95, BOOM() + 1.2), 1.6)
            c.save(); c.translate(0, hy + 120); c.scale(kb + .01, kb + .01)
            for (bx, by, r) in ((-80, 10, 40), (-30, 50, 46), (30, 50, 46), (80, 10, 40), (0, 90, 40)):
                ellipse(c, bx, by, r, r); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgba(*hexc('#B0BEC5'), 1); c.set_line_width(3); c.stroke()
            c.restore()
    return hk
def pump_arm(t):
    dy = 55 * math.sin(t * 9) if t < BOOM() else 0
    return ((-150, Y - 470), (-185, Y - 330 + dy), -1.4, 'fist', -1, .5, .2)
def back(t, G, A):
    xmas_tree(380)
    santa(t)
    A['st']['outfit'] = dict(hat=hat_beard(t))
def props_(t, G, A):
    del HAND_LOG[:]
    ph = hand(PH, 'L')
    S = A['S']; hx, hy = head_of('papa', A['x'], S)
    if ph and t < BOOM():
        # pompa: cilindro dalla mano al pavimento + tubo verso il Babbo
        rrect(c, ph[0] - 18, ph[1] + 10, 36, FL - 20 - ph[1], 8); fs('#43A047', 5)
        rrect(c, ph[0] - 50, ph[1] - 4, 100, 18, 8); fs('#263238', 3)
        rrect(c, ph[0] - 50, FL - 28, 100, 20, 6); fs('#263238', 3)
        c.move_to(ph[0] - 18, FL - 40); c.curve_to(ph[0] - 120, FL - 10, SX + 160, FL - 5, SX + 60, FL - 40)
        c.set_source_rgb(*hexc('#263238')); c.set_line_width(10); c.stroke()
        # sbuffi d'aria
        if (t * 9) % 6.28 < 3.14:
            text(c, 'PSSS', SX + 200, FL - 60, 36, '#FFFFFF', '#78909C', 5)
    if BOOM() <= t < BOOM() + 1.6:
        u = seg(t, BOOM(), BOOM() + 1.6)
        k = ease_out_back(seg(t, BOOM(), BOOM() + .2), 1.8)
        if t < BOOM() + .9: text(c, 'BOOM!', SX, 380, 150 * k + 1, '#FFFFFF', '#E53935', 11)
        for j in range(12):
            a = j * .52 + .3
            r = 120 + 900 * u
            px = SX + r * math.cos(a); py = 500 - r * math.sin(a) * .6 + 900 * u * u
            c.save(); c.translate(px, py); c.rotate(t * 8 + j)
            rrect(c, -30, -16, 60, 32, 8); fs('#E53935' if j % 3 else '#FFFFFF', 4); c.restore()
    # il cappello cade su papà
    if BOOM() + .2 <= t < BOOM() + .7:
        u = seg(t, BOOM() + .2, BOOM() + .7)
        x = SX + (hx - SX) * u; y = 150 + (hy - 230 * S - 150) * u - 180 * math.sin(math.pi * u)
        c.save(); c.translate(x, y); c.rotate(t * 10)
        c.move_to(-80, 40); c.curve_to(-60, -80, 40, -80, 90, -40); c.line_to(80, 40); c.close_path(); fs('#E53935', 5)
        c.restore()
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['jy'] = 8 * abs(math.sin(t * 9))
    A['st']['lean'] = -.06 + .04 * math.sin(t * 9)
    A['st'].update(look=-.9, smile=1, lid=.1, brows=BROWS['raised'], armL=pump_arm(t), armR=ADULT['proud']['R'])
    G['st'].update(look=.9, smile=.6, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_g1(G, A, t):
    A['st'].update(armL=pump_arm(t), armR=ADULT['proud']['R'], smile=1, look=-.9)
    A['jy'] = 8 * abs(math.sin(t * 9)); A['st']['lean'] = -.06 + .04 * math.sin(t * 9)
    G['st'].update(look=.9, smile=-.3, brows=BROWS['worried'], armL=G2['shock']['L'], armR=G2['explain']['R'])
    G['jy'] = 6 * abs(math.sin(t * 5))
def p_p2(G, A, t):
    A['st'].update(armL=pump_arm(t * 1.6), armR=ADULT['proud']['R'], smile=1, lid=.3, look=-.9, brows=BROWS['angry'])
    A['jy'] = 10 * abs(math.sin(t * 14)); A['st']['lean'] = -.08 + .05 * math.sin(t * 14)
    G['st'].update(look=.9, smile=-.5, brows=BROWS['shock'], shockface=True, armL=G2['shock']['L'], armR=G2['shock']['R'])
    G['jy'] = 0
def p_boom(G, A, t):
    u = seg(t, BOOM(), BOOM() + .4)
    A['jy'] = 50 * math.sin(math.pi * u)
    A['st']['lean'] = .22 * math.sin(math.pi * seg(t, BOOM(), BOOM() + .8))
    A['st'].update(look=-.9, smile=-.5, lid=0, brows=BROWS['shock'], shockface=t < BOOM() + 1.3, armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    G['jy'] = 40 * math.sin(math.pi * seg(t, BOOM(), BOOM() + .4))
    G['st'].update(shockface=t < BOOM() + .8, look=.9, armL=G2['shock']['L'], armR=G2['shock']['R'])
    if t > BOOM() + 1.0:
        G['st'].update(shockface=False, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
def p_g2(G, A, t):
    A['jy'] = 0; A['st']['lean'] = .02 * math.sin(t * 3)
    A['st'].update(shockface=False, look=-.9, smile=-.3, lid=.3, brows=BROWS['worried'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['jy'] = 6 * abs(math.sin(t * 7))
    G['st'].update(shockface=False, look=.9, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
    if t > m('G2_end') + .2:
        G['st'].update(laugh=1, lid=.6, armL=G2['laughpose']['L'], armR=G2['laughpose']['R']); G['jy'] = 14 * abs(math.sin(t * 9))
        A['st'].update(smile=.6, lid=.4, brows=BROWS['raised'], armL=ADULT['shrug']['L'], armR=ADULT['shrug']['R'])
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'G1', 'P2', 'G2'], spk=['papa', 'gigi', 'papa', 'gigi'], punch='G2', props=props_,
            poses=[('j105_in', p_in), ('G1', p_g1), ('P2', p_p2), ('boom', p_boom), ('G2', p_g2)],
            cam=[('j105_in', (.85, 1130, 600)), (lambda: m('P1') - .05, (.85, 1130, 600)), (lambda: m('G1') - .05, (.8, 900, 560)),
                 (lambda: m('P2') - .05, (.8, 1100, 560)), (lambda: m('boom') - .05, (.8, 1100, 560)), (lambda: m('G2') - .05, (.72, 970, 560)), (lambda: m('G2_end') + .1, (.82, 990, 540))],
            burst=(880, 290, 'HO HO HO!', '#E53935'))
SEQ = [('mark','j105'),('mark','j105_in'),('pause',0.4),
 ('line','papa',"Guardate il mio Babbo Natale gonfiabile! Adesso lo gonfio!",'P1'),('pause',0.3),
 ('line','gigi',"Papà... forse basta così!",'G1'),('pause',0.2),
 ('line','papa',"Ancora un pochino!",'P2'),('pause',0.5),('mark','boom'),('pause',1.6),
 ('line','gigi',"Papà, adesso il Babbo Natale sei tu!",'G2'),('pause',2.4),('mark','j105_end'),('pause',1.0)]
