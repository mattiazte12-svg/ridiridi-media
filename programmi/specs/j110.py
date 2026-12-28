# La foto con l'autoscatto: papà corre per entrare nella foto, inciampa nella macchinina e vola -> FLASH
# -> Gigi: "si vedono solo le tue scarpe!" (la foto lo mostra) -> secondo flash con papà a occhi chiusi
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 420, 1230
CAMX = 250
TOYX = 760
def RUN(): return m('run')
def TRIP(): return m('trip')
def FLASH(): return TRIP() + .25
def LAND(): return TRIP() + .9
def F2(): return m('G2_end') + .4
def tripod(t):
    c.save(); c.translate(CAMX, FL)
    for d in (-60, 0, 60): c.move_to(0, -330); c.line_to(d, 0)
    c.set_source_rgb(*hexc('#424242')); c.set_line_width(8); c.stroke()
    rrect(c, -70, -420, 140, 92, 14); fs('#37474F', 6)
    ellipse(c, 40, -374, 30, 30); fs('#90A4AE', 5); ellipse(c, 40, -374, 16, 16); fs('#263238', 3)
    blink = (RUN() < t < FLASH() and int(t * 6) % 2 == 0)
    ellipse(c, -40, -404, 9, 9); fs('#F44336' if blink else '#7f0000', 2)
    c.restore()
def toy(t):
    x = TOYX + (220 * seg(t, TRIP(), TRIP() + .5) if t >= TRIP() else 0)
    c.save(); c.translate(x, FL - 26); c.rotate(seg(t, TRIP(), TRIP() + .5) * 6 if t >= TRIP() else 0)
    rrect(c, -46, -22, 92, 34, 10); fs('#E53935', 5); rrect(c, -22, -40, 44, 22, 6); fs('#90CAF9', 4)
    for d in (-28, 28): ellipse(c, d, 14, 13, 13); fs('#263238', 3)
    c.restore()
def photo(t, k, closed=False):
    c.save(); c.translate(610, 320); c.scale(.88 * k, .88 * k); c.rotate(-.06)
    rrect(c, -170, -190, 340, 390, 10); fs('#FFFFFF', 6)
    rrect(c, -150, -170, 300, 300, 4); fs('#FFE0B2', 3)
    # Gigi sorridente in foto
    ellipse(c, -10, 30, 70, 76); fs('#FFCC99', 5)
    ellipse(c, -10, -36, 76, 40); fs('#6D4C41', 4)
    for d in (-36, 16): ellipse(c, d, 20, 10, 12); fs('#263238', 2)
    c.move_to(-50, 64); c.curve_to(-30, 92, 10, 92, 30, 64); c.set_source_rgb(*hexc('#263238')); c.set_line_width(5); c.stroke()
    ellipse(c, -10, 140, 90, 40); fs('#FDD835', 4)
    # le gambe e le scarpe di papà che spuntano dall'alto
    for d in (-70, 70):
        c.save(); c.translate(d, -170); c.rotate(.25 if d < 0 else -.25)
        rrect(c, -22, -10, 44, 70, 8); fs('#283593', 4)
        c.move_to(-30, 56); c.curve_to(-34, 96, 60, 100, 62, 70); c.line_to(22, 56); c.close_path(); fs('#3E2723', 5)
        c.move_to(-8, 64); c.line_to(14, 62); c.set_source_rgb(1, 1, 1); c.set_line_width(3); c.stroke()
        c.restore()
    rrect(c, -170, -190, 340, 22, 0); fs('#FFFFFF', 0)
    text(c, 'FOTO DI FAMIGLIA', 0, 178, 26, '#455A64', '#FFFFFF', 0)
    c.restore()
def back(t, G, A):
    xmas_tree(1500)
    tripod(t)
    toy(t)
def props_(t, G, A):
    del HAND_LOG[:]
    if RUN() <= t < FLASH():
        n = max(1, 10 - int((t - RUN()) / ((FLASH() - RUN()) / 10)))
        text(c, str(n), CAMX, FL - 470, 56, '#FFFFFF', '#E53935', 6)
    for f in (FLASH(), F2()):
        if f <= t < f + .35:
            a = 1 - (t - f) / .35
            c.rectangle(-500, -500, 3000, 2500); c.set_source_rgba(1, 1, 1, .9 * a); c.fill()
            if t < f + .2: text(c, 'FLASH!', CAMX + 220, 300, 90, '#FFFFFF', '#FBC02D', 8)
    if TRIP() <= t < TRIP() + .6:
        text(c, 'OPS!', TOYX, FL - 260, 80, '#FFFFFF', '#E53935', 8)
    k = ease_out_back(seg(t, m('G2') - .1, m('G2') + .3), 1.5) if t >= m('G2') - .1 else 0
    if k > 0: photo(t, .95 * k)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['jy'] = 0; A['st']['lean'] = .02 * math.sin(t * 3)
    A['st'].update(look=-.9, smile=1, lid=.1, brows=BROWS['raised'], armL=ADULT['explain']['L'] if 'explain' in ADULT else ADULT['rest']['L'], armR=ADULT['proud']['R'])
    G['jy'] = 4 * abs(math.sin(t * 5))
    G['st'].update(look=-.9, smile=1, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def run_x(t):
    if t < RUN(): return AX
    if t < TRIP(): return AX + (TOYX - 40 - AX) * seg(t, RUN(), TRIP())
    if t < LAND(): return TOYX - 40 + 160 * seg(t, TRIP(), LAND())
    return TOYX + 120
def p_run(G, A, t):
    A['x'] = run_x(t); A['jy'] = 0
    stride(A, 'papa', t, RUN(), TRIP(), 1, speed=14, amp=1.0, bob=14, lean=.08)
    A['st'].update(smile=.4, lid=0, brows=BROWS['shock'], armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    G['jy'] = 0
    G['st'].update(look=-.9, smile=.3, brows=BROWS['worried'], armL=G2['explain']['L'] if 'explain' in G2 else G2['rest']['L'], armR=G2['explain']['R'])
def p_trip(G, A, t):
    A['x'] = run_x(t)
    A['st'].update(walk=0, walkamp=0, turn=.6)
    u = seg(t, TRIP(), LAND())
    A['jy'] = 420 * math.sin(math.pi * u)
    A['st']['lean'] = .5 * math.sin(math.pi * u)
    A['st'].update(look=.9, shockface=True, smile=-.6, brows=BROWS['shock'], armL=ADULT['shock']['L'], armR=ADULT['shock']['R'])
    if t > LAND():
        A['jy'] = 0; dk = math.exp(-(t - LAND()) * 2)
        A['st']['lean'] = .15 * math.sin((t - LAND()) * 9) * dk
        A['st'].update(turn=0, shockface=t < LAND() + .8, look=-.9)
    G['st'].update(look=-.9, shockface=TRIP() < t < LAND() + .5, armL=G2['shock']['L'], armR=G2['shock']['R'])
    G['jy'] = 30 * math.sin(math.pi * seg(t, FLASH(), FLASH() + .4))
def p_g2(G, A, t):
    A['x'] = TOYX + 120; A['jy'] = 0; A['st']['lean'] = 0
    A['st'].update(turn=0, shockface=False, look=-.9, smile=-.4, lid=.3, brows=BROWS['worried'], armL=ADULT['rest']['L'], armR=ADULT['rest']['R'])
    G['jy'] = 6 * abs(math.sin(t * 7))
    G['st'].update(shockface=False, look=.9, smile=1, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
    if t >= F2():
        A['st'].update(lid=1 if t < F2() + .6 else .4, smile=-.2, brows=BROWS['worried'])
        G['st'].update(laugh=1 if t > F2() + .3 else 0, smile=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
        if t > F2() + .3: G['jy'] = 14 * abs(math.sin(t * 9))
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'G1', 'P2', 'G2'], spk=['papa', 'gigi', 'papa', 'gigi'], punch='G2', props=props_,
            poses=[('j110_in', p_in), ('run', p_run), ('trip', p_trip), ('G2', p_g2)],
            cam=[('j110_in', (.85, 420, 560)), (lambda: m('P1') - .05, (.85, 420, 560)), (lambda: m('G1') - .05, (.72, 640, 560)),
                 (lambda: m('P2') - .05, (.72, 640, 560)), (lambda: m('trip') - .05, (.72, 860, 540)), (lambda: m('G2') - .05, (.72, 940, 540)),
                 (lambda: m('G2_end') + .1, (.72, 940, 540))],
            burst=(880, 290, 'SOLO SCARPE!', '#FBC02D'))
SEQ = [('mark','j110'),('mark','j110_in'),('pause',0.3),
 ('line','papa',"Foto di famiglia! Metto l'autoscatto: dieci secondi!",'P1'),('pause',0.15),('mark','run'),('pause',0.25),
 ('line','gigi',"Papà, sbrigati! Scatta!",'G1'),('pause',0.1),
 ('line','papa',"Eccomi, eccomi!",'P2'),('pause',0.1),('mark','trip'),('pause',1.5),
 ('line','gigi',"Papà, è venuta bellissima... si vedono solo le tue scarpe!",'G2'),('pause',2.8),('mark','j110_end'),('pause',1.0)]
