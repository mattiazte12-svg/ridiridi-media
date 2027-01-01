# L'autolavaggio: papà entra con la macchina "tornerà come nuova!" -> spazzole, acqua, schiuma... col finestrino aperto
# -> esce tutto insaponato: "Perfetta! Pulitissima!" -> Gigi: "la macchina brilla... ma tu hai fatto anche lo shampoo!"
# -> "Oh nooo! Il finestrino aperto!" e gli escono le bolle
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1600, 1310
WX = 760                    # centro dell'autolavaggio
CAR_END = 1900
def WASH(): return m('wash')
def WOUT(): return m('out')
def EXIT(): return m('exit')
def car_x(t):
    if t < WASH(): return 420 + 30 * ease_io(seg(t, 0, .8))
    if t < WOUT(): return 450 + (WX + 40 - 450) * ease_io(seg(t, WASH(), WASH() + 1.0)) + 80 * seg(t, WASH() + 1.0, WOUT())
    return WX + 120 + (CAR_END - WX - 120) * ease_io(seg(t, WOUT(), WOUT() + 1.0))
def in_wash(t): return WASH() + .6 <= t < WOUT() + .3
def foam_blob(x, y, r, a=1.0):
    for dx, dy, k in ((0, 0, 1), (-r * .7, r * .2, .7), (r * .7, r * .25, .75), (-r * .3, -r * .5, .65), (r * .35, -r * .45, .6)):
        ellipse(c, x + dx, y + dy, r * k, r * k * .9); c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(.55, .75, .9, a); c.set_line_width(3); c.stroke()
def car(x, t, door):
    y = FL - 40; c.save(); c.translate(x, y); c.scale(1.55, 1.55)
    c.move_to(-230, -40); c.line_to(-230, -120); c.curve_to(-220, -150, -180, -150, -150, -150)
    c.line_to(-100, -240); c.line_to(90, -240); c.line_to(160, -150); c.curve_to(220, -150, 235, -130, 235, -90)
    c.line_to(235, -40); c.close_path(); fs('#1E88E5', 7)
    # finestrino posteriore chiuso
    c.move_to(-88, -155); c.line_to(-76, -225); c.line_to(-10, -225); c.line_to(-10, -155); c.close_path(); fs('#B3E5FC', 5)
    # finestrino anteriore APERTO (vetro abbassato: solo il bordo)
    c.move_to(5, -155); c.line_to(5, -225); c.line_to(68, -225); c.line_to(130, -155); c.close_path(); c.set_source_rgb(*hexc('#263238')); c.set_line_width(5); c.stroke()
    if t < EXIT():
        hx, hy = 52, -182
        ellipse(c, hx, hy, 34, 38); fs('#F2B48C', 4)
        c.move_to(hx - 34, hy - 10); c.curve_to(hx - 30, hy - 50, hx + 30, hy - 52, hx + 34, hy - 12); c.close_path(); fs('#4B2C16', 3)
        soap = seg(t, WASH() + .7, WASH() + 2.2) if t >= WASH() else 0
        if t < WASH() + 1.2:
            ellipse(c, hx - 12, hy - 2, 5, 6); fs('#263238', 0); ellipse(c, hx + 12, hy - 2, 5, 6); fs('#263238', 0)
            c.move_to(hx - 18, hy + 10); c.curve_to(hx - 6, hy + 20, hx + 6, hy + 20, hx + 18, hy + 10); c.set_source_rgb(*hexc('#4B2C16')); c.set_line_width(7); c.stroke()
        else:
            c.move_to(hx - 18, hy - 4); c.line_to(hx - 6, hy); c.move_to(hx + 6, hy); c.line_to(hx + 18, hy - 4)
            c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
            ellipse(c, hx, hy + 18, 9, 11); fs('#4B2C16', 3)
        if soap > 0:
            for j, (dx, dy, r) in enumerate(((0, -34, 26), (-22, -14, 18), (24, -10, 20), (0, 26, 16), (-28, 18, 14), (30, 22, 14))):
                if soap > j / 6: foam_blob(hx + dx, hy + dy, r * min(1, (soap - j / 6) * 4))
    c.move_to(-230, -95); c.line_to(235, -95); c.set_source_rgb(*hexc('#1565C0')); c.set_line_width(6); c.stroke()
    ellipse(c, -225, -110, 14, 10); fs('#FFF59D', 4)
    for d in (-1, 1):
        c.save(); c.translate(d * 145, -30); c.rotate(x * .02)
        ellipse(c, 0, 0, 48, 48); fs('#263238', 6); ellipse(c, 0, 0, 20, 20); fs('#B0BEC5', 4)
        c.move_to(-18, 0); c.line_to(18, 0); c.set_source_rgb(*hexc('#263238')); c.set_line_width(4); c.stroke(); c.restore()
    # schiuma sulla carrozzeria durante il lavaggio
    if in_wash(t):
        rr = __import__('random').Random(3)
        for j in range(14):
            fx, fy = rr.uniform(-220, 220), rr.uniform(-235, -60)
            if fx > 0 and fy < -150 and fx < 130: continue
            foam_blob(fx, fy, rr.uniform(14, 26) * min(1, seg(t, WASH() + .6, WASH() + 1.2) * 1.5), .9)
    if door > 0:
        c.save(); c.translate(0, -150); c.scale(1 - .6 * door, 1)
        rrect(c, 0, 0, 140, 110, 10); fs('#1565C0', 6); c.restore()
    c.restore()
    # macchina lucida all'uscita: scintille
    if t >= WOUT() + .5:
        for j in range(5):
            ph = (t * 1.3 + j * .2) % 1
            sx, sy = x + (-300 + j * 150), FL - 200 - 160 * ((j * 37) % 3) / 2
            sz = 26 * math.sin(math.pi * ph)
            c.move_to(sx, sy - sz); c.line_to(sx + sz * .25, sy - sz * .25); c.line_to(sx + sz, sy); c.line_to(sx + sz * .25, sy + sz * .25)
            c.line_to(sx, sy + sz); c.line_to(sx - sz * .25, sy + sz * .25); c.line_to(sx - sz, sy); c.line_to(sx - sz * .25, sy - sz * .25); c.close_path()
            c.set_source_rgb(1, 1, .85); c.fill()
def wash_back(t):
    # struttura dell'autolavaggio (dietro la macchina)
    for px in (WX - 380, WX + 380):
        rrect(c, px - 26, FL - 620, 52, 620, 8); fs('#90A4AE', 6)
    rrect(c, WX - 420, FL - 700, 840, 100, 14); fs('#1565C0', 7)
    text(c, 'AUTOLAVAGGIO', WX, FL - 650, 58, '#FFFFFF', '#1565C0', 0)
    for k in range(7):
        ellipse(c, WX - 300 + k * 100, FL - 592, 14, 10); fs('#607D8B', 3)
def wash_front(t):
    # spazzola verticale rotante e rullo in alto, acqua che scende (davanti alla macchina)
    on = WASH() + .3 <= t < WOUT() + .4
    ph = t * 14 if on else 0
    bx = WX + 60
    c.save(); rrect(c, bx - 70, FL - 580, 140, 560, 50); c.clip()
    rrect(c, bx - 70, FL - 580, 140, 560, 50); c.set_source_rgba(*hexc('#E53935'), .85); c.fill()
    for k in range(-2, 12):
        yy = FL - 580 + ((k * 55 + ph * 10) % 660) - 50
        c.move_to(bx - 80, yy); c.curve_to(bx - 20, yy + 30, bx + 20, yy - 30, bx + 80, yy)
        c.set_source_rgba(1, .8, .8, .8); c.set_line_width(12); c.stroke()
    c.restore()
    rrect(c, bx - 70, FL - 580, 140, 560, 50); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    rrect(c, bx - 10, FL - 600, 20, 40, 4); fs('#607D8B', 4)
    if on:
        for k in range(40):
            xx = WX - 320 + (k * 71) % 640; v = (t * 2.2 + k * .137) % 1
            yy = FL - 585 + v * 420
            c.move_to(xx, yy); c.line_to(xx, yy + 26); c.set_source_rgba(.4, .75, 1, .8); c.set_line_width(5); c.stroke()
        if int(t * 3) % 2 == 0:
            text(c, 'SCRUB SCRUB!', WX, FL - 470, 56, '#FFFFFF', '#E53935', 6)
CUR_GA = [None, None]
def back(t, G, A):
    wash_back(t)
    door = seg(t, EXIT() - .3, EXIT()) * (1 - seg(t, EXIT() + .6, EXIT() + .9)) if t >= EXIT() - .3 else 0
    car(car_x(t), t, door)
    A['st']['outfit'] = dict(hat=foam_hat(t))
    CUR_GA[0], CUR_GA[1] = G, A
    if t >= m('fine'): p_fine(G, A, t)
    elif t >= m('G1_end'): p_g1(G, A, t)
def foam_hat(t):
    def hk(hy):
        if t < EXIT(): return
        # schiuma sulla testa e sui baffi, gocce che cadono
        for (dx, dy, r) in ((0, -200, 80), (-110, -150, 60), (110, -150, 62), (-60, -235, 55), (70, -230, 58), (-170, -60, 40), (175, -70, 42)):
            foam_blob(dx, hy + dy, r)
        foam_blob(-40, hy + 92, 30); foam_blob(40, hy + 92, 30)
        foam_blob(-150, hy + 330, 38); foam_blob(130, hy + 420, 34)
        for j in range(4):
            d = ((t * 1.8 + j * .25) % 1)
            ellipse(c, -160 + j * 110, hy - 60 + 160 * d, 11, 16); c.set_source_rgba(.45, .75, 1, .95 * (1 - d)); c.fill()
    return hk
def front_(t):
    front_capture(t)
    wash_front(t)
def props_(t, G, A):
    del HAND_LOG[:]
    if t >= m('fine') + .5:
        # bolle che escono dalla testa di papà
        hx, hy = head_of('papa', A['x'], A['S'], A.get('jy', 0))
        for j in range(7):
            v = ((t - m('fine') - .5) * .45 + j / 7) % 1
            bx = hx - 80 + j * 30 + 40 * math.sin(t * 2 + j); by = hy - 120 - v * 420
            r = 14 + 10 * (j % 3)
            ellipse(c, bx, by, r, r); c.set_source_rgba(.85, .95, 1, .5 * (1 - v)); c.fill_preserve()
            c.set_source_rgba(.5, .75, .95, .9 * (1 - v)); c.set_line_width(3); c.stroke()
            ellipse(c, bx - r * .35, by - r * .35, r * .25, r * .2); c.set_source_rgba(1, 1, 1, .9 * (1 - v)); c.fill()
def p_in(G, A, t):
    A['x'] = -900; G['x'] = GX
    G['st'].update(look=.9, smile=.5, brows=BROWS['raised'])
def p_out(G, A, t):
    # Gigi aspetta all'uscita e guarda la macchina che esce
    G['x'] = GX
    G['st'].update(look=-.9 if t < WOUT() + .8 else .9, smile=.6, brows=BROWS['raised'])
def p_exit(G, A, t):
    p_out(G, A, t)
    u = seg(t, EXIT(), EXIT() + .9)
    A['x'] = CAR_END - 120 + (AX - CAR_END + 120) * ease_io(u)
    if u < 1: stride(A, 'papa', t, EXIT(), EXIT() + .9, -1, speed=9, amp=.6)
    else: A['st'].update(walk=0, walkamp=0, turn=0)
    A['jy'] = 0
    A['st'].update(look=-.9, smile=1, lid=.35, brows=BROWS['raised'], armL=ADULT['proud']['L'] if 'proud' in ADULT else ADULT['rest']['L'], armR=ADULT['proud']['R'] if 'proud' in ADULT else ADULT['rest']['R'])
def p_g1(G, A, t):
    p_exit(G, A, t)
    A['st'].update(look=-.9, smile=.8, lid=.3)
    G['jy'] = 6 * abs(math.sin(t * 7))
    G['st'].update(look=.9, smile=1, lid=.2, brows=BROWS['raised'], armR=G2['explain']['R'])
HEAD_L = ((-215, Y - 600), (-178, Y - 775), -math.pi / 2 + .25, 'open', -1, .2, .6)
HEAD_R = ((215, Y - 600), (178, Y - 775), -math.pi / 2 - .25, 'open', 1, .2, .6)
POINT_R = ((225, Y - 530), (370, Y - 560), -.1, 'open', 1, .1, .8)
FACEPALM = ((190, Y - 620), (60, Y - 835), -2.7, 'open', 1, 0, 1)
def p_fine(G, A, t):
    p_exit(G, A, t)
    r = t - m('fine'); pe = m('P3_end') - m('fine')
    A['jy'] = 44 * math.sin(math.pi * seg(r, 0, .4))
    if r < .45:
        # salto di spavento, mani in alto
        A['st'].update(look=-.5, smile=-.6, lid=0, brows=BROWS['shock'], shockface=True, armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    elif r < pe - 1.3:
        # "Oh nooo!": mani nei capelli insaponati, dondola disperato
        k = ease_io(seg(r, .45, .7))
        A['st'].update(look=-.2, smile=-.9, lid=0, brows=BROWS['worried'], shockface=True,
                       armL=arm(ADULT['shock']['L'], HEAD_L, k), armR=arm(ADULT['shock']['R'], HEAD_R, k))
        A['st']['lean'] = .09 * math.sin(r * 7)
        A['jy'] += 10 * abs(math.sin(r * 7))
    elif r < pe + .3:
        # "il finestrino aperto!": indica la macchina
        k = ease_out_back(seg(r, pe - 1.3, pe - 1.0), 1.5)
        A['st'].update(look=.9, turn=.4, smile=-.7, lid=0, brows=BROWS['worried'], shockface=False,
                       armL=HEAD_L, armR=arm(HEAD_R, POINT_R, k))
        A['st']['lean'] = .04 * math.sin(r * 9)
    else:
        k = ease_io(seg(r, pe + .3, pe + .6))
        A['st'].update(look=-.3, turn=0, smile=-.5, lid=.4, brows=BROWS['worried'], shockface=False,
                       armL=arm(HEAD_L, ADULT['rest']['L'], k), armR=arm(POINT_R, FACEPALM, k))
    G['st'].update(look=.9, brows=BROWS['raised'])
    if r > .7:
        G['st'].update(laugh=1, smile=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
        G['jy'] = 14 * abs(math.sin(t * 9))
W1 = (.8, 600, 690)
W2 = (.82, 640, 690)
W3 = (.78, 1490, 680)
SPEC = dict(bg=bg_esterno, back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'P2', 'G1', 'P3'], spk=['papa', 'papa', 'gigi', 'papa'], punch='G1', props=props_,
            poses=[('j118_in', p_in), ('out', p_out), ('exit', p_exit), ('G1', p_g1), ('fine', p_fine)],
            cam=[('j118_in', W1), (lambda: m('P1') - .1, W1), (lambda: m('P1_end') + .05, W1), (lambda: m('wash') + .8, W2),
                 (lambda: m('out') + .6, W3), (lambda: m('P2') - .1, W3), (lambda: m('P2_end') + .05, W3), (lambda: m('G1') - .1, W3), (lambda: m('G1_end') + .05, W3),
                 (lambda: m('fine'), W3), (lambda: m('P3') - .1, W3), (lambda: m('P3_end') + .05, W3), (lambda: m('j118_end') + .4, W3)],
            burst=(1450, 900, 'SHAMPOO!', '#29B6F6'))
SEQ = [('mark','j118'),('mark','j118_in'),('pause',0.5),
 ('line','papa',"Autolavaggio! La macchina tornerà come nuova!",'P1'),('pause',0.2),('mark','wash'),('pause',3.2),('mark','out'),('pause',1.3),('mark','exit'),('pause',1.0),
 ('line','papa',"Perfetta! Pulitissima!",'P2'),('pause',0.3),
 ('line','gigi',"Papà, la macchina brilla... ma tu hai fatto anche lo shampoo!",'G1'),('pause',0.3),('mark','fine'),('pause',0.2),
 ('line','papa',"Oh nooo! Il finestrino aperto!",'P3'),('pause',2.4),('mark','j118_end'),('pause',1.0)]
