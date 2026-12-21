# Le mutande rosse di Capodanno sopra i pantaloni -> "Capitan Cotechino!"
exec(open('/home/claude/peratoons/specs/xmas_common.py').read())
AX, GX = 1180, 640
BELT = 395     # distanza testa -> cintura (in unità S), da regolare
def festoni(t):
    cols = ['#E53935', '#FFD54F', '#42A5F5', '#AB47BC']
    for k in range(4):
        x0 = 380 + k * 330
        c.move_to(x0, 170); c.curve_to(x0 + 80, 260, x0 + 250, 260, x0 + 330, 170)
        c.set_source_rgb(*hexc(cols[k])); c.set_line_width(10); c.stroke()
    text(c, 'BUON 2027!', 900, 310, 64, '#FFD54F', '#6A1B9A', 8)
def briefs(A, t):
    S = A['S']; hx, hy = head_of('papa', A['x'], S)
    x = A['x']; y = hy + BELT * S
    c.move_to(x - 120 * S, y); c.line_to(x + 120 * S, y); c.line_to(x + 125 * S, y + 60 * S)
    c.curve_to(x + 60 * S, y + 80 * S, x + 25 * S, y + 120 * S, x + 20 * S, y + 150 * S); c.line_to(x - 20 * S, y + 150 * S)
    c.curve_to(x - 25 * S, y + 120 * S, x - 60 * S, y + 80 * S, x - 125 * S, y + 60 * S); c.close_path(); fs('#E53935', 6)
    rrect(c, x - 122 * S, y - 6 * S, 244 * S, 22 * S, 6); fs('#FFFFFF', 4)
    sticker(c, '🍀', x, y + 60 * S, 40)
    # mantello (la tovaglia rossa)
def cape(A, t):
    S = A['S']; hx, hy = head_of('papa', A['x'], S)
    sw = 12 * math.sin(t * 5)
    c.move_to(hx - 90 * S, hy + 130 * S); c.line_to(hx + 90 * S, hy + 130 * S)
    c.line_to(hx + 210 * S + sw, hy + 620 * S); c.line_to(hx - 160 * S + sw, hy + 640 * S); c.close_path(); fs('#B71C1C', 6)
def back(t, G, A):
    festoni(t)
    if t >= m('P1'): cape(A, t)
def props_(t, G, A):
    del HAND_LOG[:]
    briefs(A, t)
    if m('G1') + .9 <= t:
        k = ease_out_back(seg(t, m('G1') + .9, m('G1') + 1.2), 1.5)
        S = A['S']; hx, hy = head_of('papa', A['x'], S)
        # stemma sul petto: un cotechino con le lenticchie
        ellipse(c, A['x'], hy + 260 * S, 70 * k + 1, 50 * k + 1); fs('#FFD54F', 5)
        rrect(c, A['x'] - 42 * k, hy + 245 * S, 84 * k + 1, 30 * k + 1, 14); fs('#A1887F', 4)
def p_in(G, A, t):
    A['x'] = AX; G['x'] = GX
    A['st'].update(look=-.9, smile=1, brows=BROWS['raised'], armL=ADULT['proud']['L'], armR=ADULT['proud']['R'])
    G['st'].update(look=.9, smile=0, brows=BROWS['shock'], shockface=True, armL=G2['shock']['L'], armR=G2['shock']['R'])
def p_p1(G, A, t):
    G['st'].update(shockface=False, smile=.2, brows=BROWS['puzzled'], armL=G2['rest']['L'], armR=G2['rest']['R'])
def p_g1(G, A, t):
    A['st'].update(look=-.9, smile=1, lid=.2, brows=BROWS['raised'], armL=ADULT['proud']['L'], armR=ADULT['proud']['R'])
    G['st'].update(smile=1, lid=.2, brows=BROWS['raised'], armR=G2['explain']['R'])
SPEC = dict(bg=lambda t: bg_salotto2(t, 0), back=back, front=front_capture, ax=AX, gx=GX, adult='papa',
            lines=['P1', 'G1'], spk=['papa', 'gigi'], punch='G1', props=props_,
            poses=[('j99_in', p_in), ('P1', p_p1), ('G1', p_g1)],
            cam=[('j99_in', (1.0, 920, 560)), (lambda: m('G1') - .05, (1.0, 940, 560))],
            burst=(880, 290, 'CAPITAN COTECHINO!', '#E53935'))
SEQ = [('mark','j99'),('mark','j99_in'),('sfx','whistle',0.1),('pause',0.9),
 ('line','papa',"A Capodanno le mutande rosse portano fortuna!",'P1'),('pause',0.4),
 ('line','gigi',"Papà, sembri un supereroe... Capitan Cotechino!",'G1'),('sfx','rimshot',0.25),('pause',2.2),('mark','j99_end'),('pause',1.1)]
