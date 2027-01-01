# Il parcheggio: mille manovre (avanti, indietro...) -> "Parcheggiato al millimetro!" -> papà scende tutto sudato
# -> Gigi: "ma quello è il posto delle biciclette!" -> fischio del vigile, la MULTA gli si attacca in fronte -> "Nooo! Una multa!"
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1230, 1470
CX0 = 560
def PARK(): return m('P1_end') + .2
def EXIT(): return m('exit')
def SIGN(): return m('G1') + 1.6
def FINE(): return m('G1_end') + .35
def car_x(t):
    if t < PARK():
        v = t
        return CX0 + 70 * math.sin(v * 3.4) + 20 * math.sin(v * 9.1)
    u = seg(t, PARK(), PARK() + .5)
    x0 = CX0 + 70 * math.sin(PARK() * 3.4) + 20 * math.sin(PARK() * 9.1)
    return x0 + (CX0 - x0) * ease_io(u)
def car(x, t, door):
    y = FL - 40; c.save(); c.translate(x, y); c.scale(1.55, 1.55); c.translate(0, 5 * abs(math.sin(t * 10)) * (t < PARK()))
    c.move_to(-230, -40); c.line_to(-230, -120); c.curve_to(-220, -150, -180, -150, -150, -150)
    c.line_to(-100, -240); c.line_to(90, -240); c.line_to(160, -150); c.curve_to(220, -150, 235, -130, 235, -90)
    c.line_to(235, -40); c.close_path(); fs('#E53935', 7)
    # finestrini, con papà al volante dietro
    c.move_to(-88, -155); c.line_to(-76, -225); c.line_to(-10, -225); c.line_to(-10, -155); c.close_path(); fs('#B3E5FC', 5)
    c.move_to(5, -155); c.line_to(5, -225); c.line_to(68, -225); c.line_to(130, -155); c.close_path(); fs('#B3E5FC', 5)
    if t < EXIT():
        hx, hy = 40, -178
        ellipse(c, hx, hy, 34, 38); fs('#F2B48C', 4)
        c.move_to(hx - 34, hy - 10); c.curve_to(hx - 30, hy - 50, hx + 30, hy - 52, hx + 34, hy - 12); c.close_path(); fs('#4B2C16', 3)
        ellipse(c, hx - 12, hy - 2, 5, 6); fs('#263238', 0); ellipse(c, hx + 12, hy - 2, 5, 6); fs('#263238', 0)
        c.move_to(hx - 18, hy + 14); c.curve_to(hx - 6, hy + 6, hx + 6, hy + 6, hx + 18, hy + 14); c.set_source_rgb(*hexc('#4B2C16')); c.set_line_width(7); c.stroke()
    c.move_to(-230, -95); c.line_to(235, -95); c.set_source_rgb(*hexc('#B71C1C')); c.set_line_width(6); c.stroke()
    ellipse(c, -225, -110, 14, 10); fs('#FFF59D', 4)
    for d in (-1, 1):
        c.save(); c.translate(d * 145, -30); c.rotate(x * .02)
        ellipse(c, 0, 0, 48, 48); fs('#263238', 6); ellipse(c, 0, 0, 20, 20); fs('#B0BEC5', 4)
        c.move_to(-18, 0); c.line_to(18, 0); c.set_source_rgb(*hexc('#263238')); c.set_line_width(4); c.stroke(); c.restore()
    if door > 0:
        c.save(); c.translate(0, -150); c.scale(1 - .6 * door, 1)
        rrect(c, 0, 0, 140, 110, 10); fs('#C62828', 6); c.restore()
    c.restore()
def scenery(t):
    # posto bici: righe a terra e segnale blu con la bicicletta (a sinistra, si vede quando Gigi lo indica)
    c.move_to(CX0 - 420, FL - 6); c.line_to(CX0 + 420, FL - 6); c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.stroke()
    for d in (-420, 420):
        c.move_to(CX0 + d, FL - 6); c.line_to(CX0 + d * 1.04, FL + 30); c.stroke()
    SX = CX0 + 455
    rrect(c, SX - 8, FL - 430, 16, 430, 4); fs('#90A4AE', 3)
    k = 1 + .3 * ease_out_back(seg(t, SIGN(), SIGN() + .35), 1.6) if t >= SIGN() else 1
    c.save(); c.translate(SX, FL - 500); c.scale(k, k)
    rrect(c, -85, -85, 170, 170, 18); fs('#1565C0', 6)
    c.set_source_rgb(1, 1, 1); c.set_line_width(7)
    for bx in (-38, 38): c.arc(bx, 10, 26, 0, 6.2832); c.stroke()
    c.move_to(-38, 10); c.line_to(-10, -30); c.line_to(24, -30); c.line_to(38, 10); c.move_to(-10, -30); c.line_to(4, 10); c.line_to(24, -30)
    c.move_to(-16, -40); c.line_to(-2, -40); c.move_to(24, -30); c.line_to(20, -44); c.line_to(32, -44); c.stroke()
    text(c, 'SOLO BICI', 0, 66, 24, '#FFFFFF', '#1565C0', 0)
    c.restore()
def back(t, G, A):
    scenery(t)
    door = seg(t, EXIT() - .3, EXIT()) * (1 - seg(t, EXIT() + .6, EXIT() + .9)) if t >= EXIT() - .3 else 0
    car(car_x(t), t, door)
    A['st']['outfit'] = dict(hat=fine_face(t))
def fine_face(t):
    def hk(hy):
        if t >= EXIT() and t < FINE():
            for j in range(3):   # gocce di sudore
                d = ((t * 1.5 + j * .33) % 1)
                ellipse(c, -120 + j * 120, hy - 150 + 60 * d, 12, 16); c.set_source_rgba(.55, .8, 1, .9 * (1 - d)); c.fill()
        if t >= FINE() + .45:
            c.save(); c.translate(0, hy - 60); c.rotate(-.12 + .04 * math.sin(t * 6))
            rrect(c, -95, -55, 190, 110, 6); fs('#FFFDE7', 5)
            text(c, 'MULTA', 0, -8, 40, '#C62828', '#FFFDE7', 0)
            text(c, '€ 41', 0, 36, 30, '#263238', '#FFFDE7', 0)
            c.restore()
    return hk
def props_(t, G, A):
    del HAND_LOG[:]
    S = A['S']; hx, hy = head_of('papa', A['x'], S, A.get('jy', 0))
    if t < PARK():
        ph = int(t * 2.4) % 2
        text(c, 'BIP BIP!' if ph else 'AVANTI!' if int(t * 1.2) % 2 else 'INDIETRO!', car_x(t) - 40, FL - 330, 52, '#FFFFFF', '#E53935' if ph else '#1565C0', 6)
    if PARK() <= t < PARK() + .8:
        text(c, 'PERFETTO!', CX0, FL - 330, 70, '#FFFFFF', '#2E7D32', 7)
    if FINE() <= t < FINE() + .8:
        text(c, 'FIIII!', 1500, 260, 100 * ease_out_back(seg(t, FINE(), FINE() + .2), 1.7) + 1, '#FFFFFF', '#1565C0', 9)
    if FINE() <= t < FINE() + .45:   # la multa vola in faccia
        u = seg(t, FINE(), FINE() + .45)
        x = 1700 + (hx - 1700) * u; y = 200 + (hy - 60 * S - 200) * u - 120 * math.sin(math.pi * u)
        c.save(); c.translate(x, y); c.rotate(t * 14); rrect(c, -70, -40, 140, 80, 6); fs('#FFFDE7', 4); c.restore()
    if FINE() + .45 <= t < FINE() + 1.0:
        text(c, 'SPLAT!', hx - 230, hy - 100 * S, 80, '#FFFFFF', '#C62828', 8)
def p_in(G, A, t):
    A['x'] = -900; G['x'] = GX
    G['jy'] = 0
    G['st'].update(look=-.9, smile=.4, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
    if t > PARK(): G['st'].update(smile=-.2, brows=BROWS['puzzled'])
def p_exit(G, A, t):
    u = seg(t, EXIT(), EXIT() + .9)
    A['x'] = CX0 + 250 + (AX - CX0 - 250) * ease_io(u)
    if u < 1: stride(A, 'papa', t, EXIT(), EXIT() + .9, 1, speed=9, amp=.6)
    A['jy'] = 0; A['st']['lean'] = .03 * math.sin(t * 3)
    A['st'].update(look=.9, smile=1, lid=.35, brows=BROWS['raised'], armL=ADULT['proud']['L'] if 'proud' in ADULT else ADULT['rest']['L'], armR=ADULT['proud']['R'])
    if u >= 1: A['st'].update(walk=0, walkamp=0, turn=0)
    G['st'].update(look=-.9, smile=.6, brows=BROWS['raised'])
def p_g1(G, A, t):
    A['x'] = AX; A['jy'] = 0
    A['st'].update(walk=0, walkamp=0, turn=0, look=.9, smile=.8, lid=.3, brows=BROWS['raised'], armL=ADULT['proud']['L'] if 'proud' in ADULT else ADULT['rest']['L'], armR=ADULT['proud']['R'])
    G['jy'] = 6 * abs(math.sin(t * 7))
    G['st'].update(look=-.9, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['explain']['L'] if 'explain' in G2 else G2['rest']['L'], armR=G2['rest']['R'])
    if t >= SIGN():
        A['st'].update(look=-.9, smile=-.5, lid=0, brows=BROWS['shock'], shockface=t < SIGN() + 1.0, armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
        A['jy'] = 30 * math.sin(math.pi * seg(t, SIGN(), SIGN() + .35))
def p_p3(G, A, t):
    r = t - FINE()
    A['x'] = AX
    if r < .45:
        A['st'].update(look=.9, smile=-.5, brows=BROWS['shock'], shockface=True, armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    else:
        A['jy'] = -20 * math.sin(math.pi * seg(r, .45, .75))
        A['st']['lean'] = .1 * math.sin(r * 9) * math.exp(-(r - .45) * 1.5)
        A['st'].update(look=.6, smile=-.9, lid=0, brows=BROWS['worried'], shockface=r < 1.4, armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
        G['st'].update(laugh=1 if r > .8 else 0, smile=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
        if r > .8: G['jy'] = 14 * abs(math.sin(t * 9))
SPEC = dict(bg=bg_esterno, back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'P2', 'G1', 'P3'], spk=['papa', 'papa', 'gigi', 'papa'], punch='G1', props=props_,
            poses=[('j115_in', p_in), ('exit', p_exit), ('G1', p_g1), ('fine', p_p3)],
            cam=[('j115_in', (.62, 900, 560)), (lambda: m('P1') - .05, (.62, 900, 560)), (lambda: m('P2') - .05, (.62, 900, 560)), (lambda: m('exit') - .05, (.62, 1000, 560)),
                 (lambda: m('G1') - .05, (.66, 1180, 560)), (lambda: m('fine') - .05, (.66, 1180, 540)), (lambda: m('P3') - .05, (.7, 1180, 540)), (lambda: m('P3_end') + .1, (.66, 1180, 540))],
            burst=(880, 290, 'SOLO BICI!', '#1565C0'))
SEQ = [('mark','j115'),('mark','j115_in'),('pause',0.2),
 ('line','papa',"Avanti... indietro... ancora un pochino...",'P1'),('pause',0.9),
 ('line','papa',"Ecco! Parcheggiato al millimetro!",'P2'),('pause',0.2),('mark','exit'),('pause',1.2),
 ('line','gigi',"Papà, bravissimo... ma quello è il posto delle biciclette!",'G1'),('pause',0.35),('mark','fine'),('pause',0.8),
 ('line','papa',"Nooo! Una multa!",'P3'),('pause',2.4),('mark','j115_end'),('pause',1.0)]
