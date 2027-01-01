# La nonna al telefono: papà mette il vivavoce -> la nonna urla così forte che i quadri tremano, papà allontana il telefono
# -> Gigi: "Papà, il telefono non serve... la sentiamo da casa sua!" -> nonna: "Ti ho sentito, Gigi!" e un quadro cade
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1000, 1400
def loud(t):
    # quanto urla la nonna adesso (0..1), dalla bocca "mamma" usata come voce al telefono
    return min(1.0, SM.get('mamma', 0) * 1.6) if any(m(k) <= t < m(k + '_end') + .15 for k in ('N1', 'N2', 'N3')) else 0
def shake(t, k):
    a = loud(t)
    return a * 10 * math.sin(t * 47 + k * 2.1), a * 6 * math.sin(t * 53 + k)
FALL = lambda: m('N3') + .5
def frame_pic(x, y, w, h, k, t, kind):
    dx, dy = shake(t, k); rot = .06 * loud(t) * math.sin(t * 40 + k)
    if k == 2 and t >= m('N2') + .6: rot += -.22        # il quadro storto
    c.save()
    if k == 2 and t >= FALL():
        u = seg(t, FALL(), FALL() + .45)
        if u >= 1:
            # a terra, appoggiato storto al muro
            c.translate(x + 30, 905 - h / 2 * .2); c.rotate(-.5); c.scale(1, .95)
        else:
            c.translate(x + 20 * u, y + (905 - y) * u * u); c.rotate(-.22 - 1.2 * u)
    else:
        c.move_to(x, y - h / 2 - 60); c.line_to(x - w / 3, y - h / 2); c.move_to(x, y - h / 2 - 60); c.line_to(x + w / 3, y - h / 2)
        c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        ellipse(c, x, y - h / 2 - 62, 8, 8); fs('#546E7A', 3)
        c.translate(x + dx, y + dy); c.rotate(rot)
    rrect(c, -w / 2, -h / 2, w, h, 6); fs('#8D6E63', 7)
    rrect(c, -w / 2 + 16, -h / 2 + 16, w - 32, h - 32, 4); fs('#FFF8E1', 4)
    if kind == 'sun':
        c.rectangle(-w / 2 + 18, -h / 2 + 18, w - 36, h - 36); c.set_source_rgb(*hexc('#B3E5FC')); c.fill()
        ellipse(c, 0, h / 2 - 30, w / 2 - 18, 40); c.set_source_rgb(*hexc('#81C784')); c.fill()
        ellipse(c, w / 5, -h / 6, 22, 22); fs('#FFD54F', 3)
    elif kind == 'flower':
        rrect(c, -14, 0, 28, h / 2 - 30, 6); fs('#8D6E63', 3)
        for j in range(5):
            a = j * 1.2566; ellipse(c, 24 * math.cos(a), -20 + 24 * math.sin(a), 16, 16); fs('#F48FB1', 3)
        ellipse(c, 0, -20, 14, 14); fs('#FFD54F', 3)
    else:
        # ritratto della nonna: capelli grigi raccolti e occhiali
        ellipse(c, 0, -h / 6 - 60, 34, 26); fs('#CFD8DC', 4)
        ellipse(c, 0, -h / 6, 52, 58); fs('#F2C4A0', 4)
        c.move_to(-54, -h / 6 - 10); c.curve_to(-50, -h / 6 - 70, 50, -h / 6 - 70, 54, -h / 6 - 10); c.close_path(); fs('#CFD8DC', 4)
        for sd in (-1, 1): ellipse(c, sd * 20, -h / 6 + 2, 14, 12); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.move_to(-16, -h / 6 + 28); c.curve_to(-6, -h / 6 + 38, 6, -h / 6 + 38, 16, -h / 6 + 28); c.set_line_width(4); c.stroke()
        rrect(c, -60, h / 6 - 6, 120, 70, 24); fs('#7E57C2', 4)
    c.restore()
def back(t, G, A):
    frame_pic(1290, 320, 170, 150, 0, t, 'sun')
    frame_pic(1470, 330, 120, 160, 1, t, 'flower')
    frame_pic(720, 330, 160, 200, 2, t, 'nonna')
    CUR_GA[0], CUR_GA[1] = G, A
    # la reazione automatica alla battuta non deve togliere il telefono di mano a papà
    if t >= m('N3'): p_n3(G, A, t)
    elif t >= m('G1_end'): p_g1(G, A, t)
CUR_GA = [None, None]
def phone_pos(t):
    return hand(PH, 'L')
def front_(t):
    front_capture(t)
    G, A = CUR_GA
    p = phone_pos(t)
    if p is None: return
    x, y = p
    a = loud(t); jx, jy = a * 8 * math.sin(t * 60), a * 6 * math.cos(t * 55)
    c.save(); c.translate(x + jx, y + jy - 6); c.rotate(-.15)
    rrect(c, -30, -56, 60, 112, 12); fs('#263238', 6)
    rrect(c, -22, -44, 44, 82, 6); c.set_source_rgb(*hexc('#4FC3F7') if t >= m('P1') + 1.0 else hexc('#80DEEA')); c.fill()
    if t >= m('P1') + 1.0:
        ellipse(c, 0, -10, 12, 12); fs('#FFFFFF', 2)   # icona vivavoce
        c.move_to(-6, 12); c.line_to(6, 12); c.set_source_rgb(1, 1, 1); c.set_line_width(3); c.stroke()
    c.restore()
    if a > .05:
        # onde sonore che escono dal telefono
        for j in range(3):
            r = 40 + ((t * 3 + j / 3) % 1) * 160
            c.arc(x, y, r, -.9, .9); c.set_source_rgba(1, .45, .2, (1 - (r - 40) / 160) * a); c.set_line_width(8); c.stroke()
            c.arc(x, y, r, math.pi - .9, math.pi + .9); c.stroke(); c.new_path()
    if t < m('P1'):
        if int(t * 5) % 2 == 0: text(c, 'DRIIN!', x - 40, y - 110, 56, '#FFFFFF', '#1E88E5', 6)
# pose del braccio col telefono (sinistro, verso il lato sinistro dello schermo)
PH_CHEST = ((-170, Y - 470), (-120, Y - 560), -math.pi / 2 - .2, 'open', -1, .3, .4)
PH_EAR = ((-215, Y - 540), (-190, Y - 690), -math.pi / 2 - .1, 'open', -1, .3, .4)
PH_OUT1 = ((-260, Y - 600), (-380, Y - 650), math.pi + .3, 'open', -1, .3, .4)
PH_OUT2 = ((-300, Y - 610), (-520, Y - 620), math.pi + .1, 'open', -1, .3, .4)
G_EARS_L = ((-150, Y - 390), (-178, Y - 520), -math.pi / 2 - .15, 'open', -1, .1, .6)
G_EARS_R = ((150, Y - 390), (178, Y - 520), -math.pi / 2 + .15, 'open', 1, .1, .6)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.4, smile=.3, brows=BROWS['raised'], armL=PH_CHEST, armR=ADULT['rest']['R'])
    G['st'].update(look=-.9, smile=.5, brows=BROWS['raised'])
def p_p1(G, A, t):
    u = ease_io(seg(t, m('P1') + .6, m('P1') + 1.0))
    A['st'].update(look=-.4, smile=.7, brows=BROWS['raised'], armL=arm(PH_CHEST, PH_EAR, ease_io(seg(t, m('P1'), m('P1') + .4))) if 'arm' in globals() else PH_EAR,
                   armR=arm(ADULT['rest']['R'], ADULT['explain']['R'], u) if 'arm' in globals() else ADULT['rest']['R'])
def p_n1(G, A, t):
    r = t - m('N1')
    k = ease_out_back(seg(r, .15, .45), 1.4)
    A['st'].update(armL=arm(PH_EAR, PH_OUT1, k), armR=ADULT['rest']['R'], look=-.6, smile=-.4, brows=BROWS['shock'], shockface=r < .8,
                   lean=.09 * k)
    A['jy'] = 26 * math.sin(math.pi * seg(r, .1, .4))
    G['st'].update(look=-.9, smile=-.2, brows=BROWS['shock'], armL=G_EARS_L if r > .3 else G2['rest']['L'], armR=G_EARS_R if r > .3 else G2['rest']['R'])
def p_n2(G, A, t):
    r = t - m('N2')
    k = ease_out_back(seg(r, .1, .4), 1.4)
    A['st'].update(armL=arm(PH_OUT1, PH_OUT2, k), armR=((200, Y - 560), (110, Y - 700), -math.pi / 2 + .6, 'open', 1, .1, .6),
                   look=-.7, closed=True, smile=-.6, brows=BROWS['worried'], lean=.16 * k)
    G['st'].update(look=-.9, smile=-.3, lid=.5, brows=BROWS['worried'], armL=G_EARS_L, armR=G_EARS_R)
def p_g1(G, A, t):
    A['st'].update(armL=PH_OUT2, armR=ADULT['rest']['R'], look=.9, closed=False, smile=-.2, lid=.3, brows=BROWS['worried'], lean=.1)
    G['st'].update(look=-.9, smile=.9, lid=.2, brows=BROWS['raised'], armL=G2['rest']['L'], armR=G2['explain']['R'])
def p_n3(G, A, t):
    r = t - m('N3')
    A['jy'] = 30 * math.sin(math.pi * seg(r, .05, .35))
    A['st'].update(armL=PH_OUT2, look=.9, smile=-.5, lid=0, brows=BROWS['shock'], shockface=True, lean=.14,
                   armR=ADULT['rest']['R'])
    G['jy'] = 40 * math.sin(math.pi * seg(r, .05, .4))
    G['st'].update(look=-.9, smile=-.3, lid=0, brows=BROWS['shock'], shockface=r < 1.2, armL=G_EARS_L, armR=G_EARS_R)
    if r > 1.3:
        G['st'].update(shockface=False, smile=1, laugh=1, lid=.5, armL=G2['laughpose']['L'], armR=G2['laughpose']['R'])
        A['st'].update(shockface=False, smile=.6, laugh=1, lid=.5, brows=BROWS['raised'])
def props_(t, G, A):
    if FALL() + .4 <= t < FALL() + 1.0:
        text(c, 'CRASH!', 800, 800, 70, '#FFFFFF', '#E53935', 7)
W_ = (.78, 1040, 670)
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'N1', 'N2', 'G1', 'N3'], spk=['papa', 'mamma', 'mamma', 'gigi', 'mamma'], punch='G1', props=props_,
            poses=[('j117_in', p_in), ('P1', p_p1), ('N1', p_n1), ('N2', p_n2), ('G1', p_g1), ('N3', p_n3)],
            cam=[('j117_in', W_)] + [(lambda k=k: m(k) - .1, W_) for k in ('P1', 'N1', 'N2', 'G1', 'N3')] + [(lambda k=k: m(k + '_end') + .05, W_) for k in ('P1', 'N1', 'N2', 'G1', 'N3')] + [(lambda: m('j117_end') + .4, W_)],
            burst=(1200, 880, 'LA SENTONO TUTTI!', '#FF7043'))
SEQ = [('mark','j117'),('mark','j117_in'),('pause',1.2),
 ('line','papa',"Pronto, mamma? Ti metto in vivavoce!",'P1'),('pause',0.3),
 ('line','mamma',"Ciao tesoro! Hai mangiato?!",'N1'),('pause',0.3),
 ('line','mamma',"E copriti bene, che fa freddo!",'N2'),('pause',0.4),
 ('line','gigi',"Papà, il telefono non serve... la sentiamo da casa sua!",'G1'),('pause',0.3),
 ('line','mamma',"Ti ho sentito, Gigi!",'N3'),('pause',2.6),('mark','j117_end'),('pause',1.0)]
