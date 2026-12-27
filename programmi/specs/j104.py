# Il robot aspirapolvere: "fa tutto da solo!" -> si mangia la ciabatta di papà -> Gigi: "anche i dispetti!"
# -> il robot sputa la ciabatta in testa a papà (BONK)
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1240, 560
RY = FL - 18
SLX = 1060            # ciabatta per terra vicino a papà
def EAT(): return m('eat')
def SPIT(): return m('G1_end') + .35
def HIT(): return SPIT() + .55
def robot_x(t):
    # giro per la stanza: va a sinistra sotto Gigi, torna, punta la ciabatta
    if t < EAT() - 1.0:
        return 1320 + 170 * math.sin(t * 1.9 + 1.2)
    if t < EAT():
        x0 = 1320 + 170 * math.sin((EAT() - 1.0) * 1.9 + 1.2)
        return x0 + (SLX + 110 - x0) * ease_io(seg(t, EAT() - 1.0, EAT()))
    if t < SPIT():
        return SLX + 110 + 14 * math.sin(t * 6) * (t > EAT() + .6)
    return SLX + 110
def robot(x, t, chew=0.0, spit=0.0):
    c.save(); c.translate(x, RY); c.scale(1.35, 1.35)
    ellipse(c, 0, 8, 120, 26); c.set_source_rgba(0, 0, 0, .18); c.fill()
    sq = 1 + .12 * chew * math.sin(t * 30) + .25 * spit
    c.scale(1, sq)
    ellipse(c, 0, -26, 110, 40); fs('#ECEFF1', 6)
    ellipse(c, 0, -40, 80, 22); fs('#B0BEC5', 4)
    ellipse(c, 0, -44, 18, 9); c.set_source_rgb(*hexc('#29B6F6' if (t * 3) % 1 < .6 else '#81D4FA')); c.fill()
    # occhietti cattivi
    for d in (-30, 30):
        ellipse(c, d, -20, 11, 9); fs('#263238', 2)
        ellipse(c, d + 3, -23, 3, 3); c.set_source_rgb(1, 1, 1); c.fill()
    if chew > 0 or spit > 0:
        c.move_to(-50, -32); c.line_to(-14, -26); c.move_to(50, -32); c.line_to(14, -26); c.set_source_rgb(*hexc('#263238')); c.set_line_width(5); c.stroke()
    c.restore()
    # spazzoline che girano
    for d in (-108, 108):
        c.save(); c.translate(x + d, RY - 4); c.rotate(t * 14 * (1 if d > 0 else -1))
        for k in range(3):
            c.rotate(2.09); c.move_to(0, 0); c.line_to(26, 0); c.set_source_rgb(*hexc('#455A64')); c.set_line_width(4); c.stroke()
        c.restore()
def ciabatta(x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ellipse(c, 0, 0, 38, 88); fs('#5C6BC0', 6)
    ellipse(c, 0, 8, 26, 70); fs('#9FA8DA', 3)
    c.move_to(-36, -30); c.curve_to(-40, 20, 40, 20, 36, -30); c.curve_to(30, -60, -30, -60, -36, -30); c.close_path(); fs('#3949AB', 5)
    c.restore()
def bump(t):
    def hk(hy):
        if t >= HIT() + .05:
            kk = ease_out_back(seg(t, HIT() + .05, HIT() + .35), 1.8)
            ellipse(c, 10, hy - 175, 52 * kk + .1, 40 * kk + .1); fs('#EF5350', 6)
            ellipse(c, -6, hy - 190, 14 * kk + .1, 9 * kk + .1); c.set_source_rgba(1, 1, 1, .7); c.fill()
    return hk
def back(t, G, A):
    xmas_tree(420)
    A['st']['outfit'] = dict(hat=bump(t))
def front_(t):
    front_capture(t)
    x = robot_x(t)
    chew = 1.0 if EAT() + .3 <= t < SPIT() else 0.0
    spit = math.sin(math.pi * seg(t, SPIT(), SPIT() + .3))
    # la ciabatta per terra (prima di essere mangiata)
    if t < EAT() + .35:
        u = seg(t, EAT(), EAT() + .35)
        ciabatta(SLX + (x - SLX) * u, FL - 30 + 10 * u, 1.2 * (1 - u) + .05, 1.57 + 3 * u)
    robot(x, t, chew, spit)
    if EAT() <= t < EAT() + .8:
        text(c, 'SLURP!', SLX + 40, FL - 230, 80 * ease_out_back(seg(t, EAT(), EAT() + .25), 1.6) + 1, '#FFFFFF', '#3949AB', 8)
    if chew:
        text(c, 'GNAM GNAM', x, RY - 120 - 6 * math.sin(t * 15), 44, '#FFFFFF', '#455A64', 6)
def props_(t, G, A):
    del HAND_LOG[:]
    S = A['S']; hx, hy = head_of('papa', A['x'], S)
    x = robot_x(t)
    if SPIT() <= t:
        top = hy - 205 * S
        if t < HIT():
            u = seg(t, SPIT(), HIT())
            px = x + (hx - x) * u; py = RY - 40 + (top - RY + 40) * u - 380 * math.sin(math.pi * u)
            ciabatta(px, py, 1.1, t * 16)
            if t < SPIT() + .5:
                text(c, 'PTUH!', x - 40, RY - 200, 80 * ease_out_back(seg(t, SPIT(), SPIT() + .2), 1.6) + 1, '#FFFFFF', '#3949AB', 8)
        else:
            # resta in testa a papà, che barcolla
            ciabatta(hx + 6 * math.sin((t - HIT()) * 9) * math.exp(-(t - HIT()) * 1.5), top + 10, 1.1, 1.45)
            if t < HIT() + 1.6:
                for j in range(3):
                    a = t * 7 + j * 2.1
                    sticker(c, '⭐', hx + 150 * math.cos(a), hy - 260 * S + 40 * math.sin(a), 44)
            if t < HIT() + .9:
                text(c, 'BONK!', hx - 170, hy - 260 * S, 90 * ease_out_back(seg(t, HIT(), HIT() + .25), 1.6) + 1, '#FFFFFF', '#E53935', 8)
def gigi_hop(G, t):
    # Gigi salta quando il robot gli passa sotto
    d = abs(robot_x(t) - G['x'])
    G['jy'] = 70 * max(0, 1 - d / 160) if t < EAT() else 0
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['jy'] = 4 * abs(math.sin(t * 4))
    A['st']['lean'] = -.03 + .03 * math.sin(t * 2)
    A['st'].update(look=-.9, smile=1, lid=.1, brows=BROWS['raised'], armL=ADULT['explain']['L'], armR=ADULT['proud']['R'])
    gigi_hop(G, t)
    hop = G['jy'] > 5
    G['st'].update(look=.9 if robot_x(t) > G['x'] else -.9, smile=.6 if not hop else -.2, brows=BROWS['shock'] if hop else BROWS['raised'],
                   shockface=hop, armL=G2['shock']['L'] if hop else G2['rest']['L'], armR=G2['shock']['R'] if hop else G2['rest']['R'])
def p_eat(G, A, t):
    G['jy'] = 0
    u = seg(t, EAT(), EAT() + .3)
    A['jy'] = 24 * math.sin(math.pi * u)
    A['st']['lean'] = .14 * ease_io(seg(t, EAT() + .2, EAT() + .6))
    A['st'].update(look=-.9, smile=-.5, lid=0, brows=BROWS['shock'], shockface=t < EAT() + 1.2, armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    G['st'].update(shockface=False, look=.9, smile=.8, lid=.1, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_p2(G, A, t):
    A['st']['lean'] = .16 + .03 * math.sin(t * 9)
    A['jy'] = 10 * abs(math.sin(t * 9))
    A['st'].update(shockface=False, look=-1, smile=-.6, brows=BROWS['angry'], armL=ADULT['explain']['L'], armR=ADULT['shock']['R'])
    G['st'].update(laugh=1, smile=1, lid=.6, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
    G['jy'] = 10 * abs(math.sin(t * 9))
def p_g1(G, A, t):
    A['jy'] = 0; A['st']['lean'] = .06
    A['st'].update(look=-.9, smile=-.4, brows=BROWS['worried'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['jy'] = 6 * abs(math.sin(t * 7))
    G['st'].update(laugh=0, look=.9, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
    if t >= SPIT():
        A['st'].update(look=-.6, brows=BROWS['shock'], shockface=t < HIT(), smile=-.5)
    if t >= HIT():
        A['jy'] = -24 * math.sin(math.pi * seg(t, HIT(), HIT() + .3))
        dk = math.exp(-(t - HIT()) * 1.5)
        A['st']['lean'] = .1 * math.sin((t - HIT()) * 9) * dk
        A['st'].update(shockface=t < HIT() + .6, smile=-.6, lid=.6, brows=BROWS['worried'])
        G['st'].update(laugh=1 if t > HIT() + .3 else 0, smile=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
        if t > HIT() + .3: G['jy'] = 14 * abs(math.sin(t * 9))
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'P2', 'G1'], spk=['papa', 'papa', 'gigi'], punch='G1', props=props_,
            poses=[('j104_in', p_in), ('eat', p_eat), ('P2', p_p2), ('G1', p_g1)],
            cam=[('j104_in', (0.85, 1200, 700)), (lambda: m('P1') - .05, (0.85, 1200, 700)), (lambda: m('P2') - .05, (0.95, 1150, 640)), (lambda: m('eat') - .05, (1.1, 1150, 600)), (lambda: m('G1') - .05, (1.0, 900, 560)),
                 (lambda: m('G1_end') + .3, (1.0, 1000, 540))],
            burst=(880, 290, 'DISPETTOSO!', '#3949AB'))
SEQ = [('mark','j104'),('mark','j104_in'),('pause',0.4),
 ('line','papa',"Il mio regalo di Natale: il robot aspirapolvere! Fa tutto da solo!",'P1'),('pause',0.5),('mark','eat'),('pause',1.2),
 ('line','papa',"Ehi! La mia ciabatta!",'P2'),('pause',0.4),
 ('line','gigi',"Papà, fa tutto da solo... anche i dispetti!",'G1'),('pause',3.0),('mark','j104_end'),('pause',1.0)]
