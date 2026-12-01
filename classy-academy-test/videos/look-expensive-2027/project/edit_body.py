
# ---------------- "How to Actually Look Expensive in 2027" ----------------
def P(keys, t0, t1, ts, boxes, crops=None):
    crops = crops or [None] * len(keys)
    ts = [min(ts[0], t0 + 0.05)] + list(ts[1:])
    # keys: (clip, in-point) or (clip, in-point, speed)
    return [Clip(V(kk[0]), kk[1], t, t1, b, 'cover', c, 'top', speed=(kk[2] if len(kk) > 2 else 1.0)) for kk, t, b, c in zip(keys, ts, boxes, crops)]

def labels(texts, ts, boxes, t1, col=None):
    col = WHITE if col is None else col
    return [Text(s, 'caps', 30, col, b[0] + b[2] / 2, b[1] + b[3] + 18, t + 0.2, t1, wdur=0.5, fout=0, tracking=6) for s, t, b in zip(texts, ts, boxes)]

START = round(S('H1') - 0.3, 3)   # first rendered second: the voice starts 0.3 s into the video

def build():
    sc = []
    # The video now opens directly on the street walk (the black logo intro was removed after the user's review).
    # The timeline before START is cut off at render/mux time (frames from START*30, audio from START).
    sc.append(Scene(0, START, 'black', [], logo=False, name='pre_roll_cut'))
    # ---------- HOOK ----------
    t1 = Wd('H1', 'simplest')
    sc.append(Scene(START, t1 - 0.1, None, [FS('whitecream42', 0.5, START, t1)], trans='cut', name='hook_greycoat'))
    sc.append(Scene(t1 - 0.1, S('H1b') - 0.1, None, [FS('over50walk14', 8.4, t1 - 0.1, S('H1b'))], trans='dissolve', name='hook_trench'))
    tw = Wd('H1b', 'moment')
    sc.append(Scene(S('H1b') - 0.1, tw - 0.1, None, [FS('hookwalk36', 0.3, S('H1b') - 0.1, tw)], trans='dissolve', name='not_flashy'))
    sc.append(Scene(tw - 0.1, S('H2') - 0.1, None, [FS('hookwalk12', 0.3, tw - 0.1, S('H2'))], trans='dissolve', name='walk_by'))
    tb, tm = Wd('H2', 'beige'), Wd('H2', 'minimalism')
    sc.append(Scene(S('H2') - 0.1, S('H2b') - 0.1, 'caramel',
                    P([('ivorycamel43', 0.4), ('ivorycamel15', 0.4), ('ivorycamel19', 1.0)], S('H2') - 0.1, S('H2b'),
                      [S('H2') + 0.4, tb - 0.1, tm - 0.1], PANEL3), trans='dissolve', name='beige_formula'))
    sc.append(Scene(S('H2b') - 0.1, S('H3') - 0.1, None, [FS('beige42', 0.3, S('H2b') - 0.1, S('H3'), speed=0.68)], trans='dissolve', name='same_uniform'))
    tsh, tdw, tdt = Wd('H3', 'shifted'), Wd('H3', 'designer'), Wd('H3', 'details')
    sc.append(Scene(S('H3') - 0.1, tsh + 0.6, None, [FS('texture42', 7.5, S('H3') - 0.1, tsh + 0.7)], trans='dissolve', name='shifted'))
    sc.append(Scene(tsh + 0.6, tdt - 1.0, None, [FS('over50walk3', 1.0, tsh + 0.6, tdt - 0.9)], trans='dissolve', name='no_designer'))
    sc.append(Scene(tdt - 1.0, S('H4') - 0.1, None, [FS('over50walk36', 9.8, tdt - 1.0, S('H4'))], trans='dissolve', name='small_details'))
    tt = S('H4') - 0.1; te = E('H4') + 0.3; tmid = Wd('H4', 'today')
    T1 = Text('The Classy Elegance', 'serif', 46, WHITE, W / 2, 330, tt + 0.4, te, wdur=0.3, fout=0.4, shadow=True, fade_in=True)
    T2 = Text('How to Actually Look', 'script', 112, WHITE, W / 2, 400, tmid, te, wdur=0.7, fout=0.4, shadow=True)
    T3 = Text('Expensive in 2027', 'script', 124, WHITE, W / 2, 540, tmid + 0.6, te, wdur=0.7, fout=0.4, shadow=True)
    sc.append(Scene(tt, te, None, [FS('whitecream6', 1.0, tt, tmid + 0.2), FS('texture38', 10.0, tmid, te), Dim(0.25, tt, te), T1, T2, T3],
                    trans='dissolve', name='title'))
    sc.append(Scene(te, E('H5') + 0.45, 'caramel',
                    P([('cableknit29', 1.0), ('texture42', 3.0), ('beltcoat24', 1.0)], te, E('H5') + 0.5,
                      [te + 0.1, te + 1.3, Wd('H5', 'four') - 0.1], PANEL3, [None, None, (0, 0, 720, 850)]),
                    trans='dissolve', out_white=0.5, name='teaser'))

    # ---------- 1. TEXTURE ----------
    sc.append(card(1, 'Dress in Textures', E('H5') + 0.45, E('A1') + 0.45))
    t0 = E('A1') + 0.45
    tw0 = Wd('A2', 'when')
    sc.append(Scene(t0, tw0 - 0.2, None, [FS('pleats25', 6.0, t0, tw0)], name='neutral_outfit'))
    sc.append(white_quote([('When every piece has the same flat finish,', 'serif', 50, tw0),
                           ('there is no depth.', 'script', 96, Wd('A2', 'depth') - 0.3)], tw0 - 0.2, S('A3') - 0.1, trans='dissolve'))
    sc.append(Scene(S('A3') - 0.1, S('A4') - 0.1, 'cream', [
        Text('THE THREE-TEXTURE RULE', 'caps', 64, INK, W / 2, 380, S('A3') + 0.2, S('A4') - 0.1, wdur=0.8, fout=0, tracking=14),
        Text('three textures, one outfit', 'script', 84, INK, W / 2, 500, Wd('A3', 'combine') - 0.1, S('A4') - 0.1, wdur=0.8, fout=0)],
        trans='dissolve', name='rule'))
    k1, k2, k3, k4 = Wd('A4', 'ribbed'), Wd('A4', 'satin'), Wd('A4', 'suede'), Wd('A4', 'croc')
    ts = [k1 - 0.1, k2 - 0.1, k3 - 0.1, k4 - 0.1]
    sc.append(Scene(S('A4') - 0.1, S('A5') - 0.1, 'caramel',
                    P([('cableknit29', 9.0), ('texture13', 7.0), ('suedeboots41', 4.4), ('crocbag20', 6.0)], S('A4') - 0.1, S('A5'), ts, P4,
                      [None, (0, 400, 720, 880), (0, 500, 720, 780), None]) +
                    labels(['KNIT', 'SATIN', 'SUEDE', 'LEATHER'], ts, P4, S('A5')), trans='dissolve', name='three_textures'))
    c1, c2, c3 = Wd('A5', 'black'), Wd('A5', 'cream'), Wd('A5', 'chocolate')
    tc = Wd('A5', 'contrast')
    sc.append(Scene(S('A5') - 0.1, tc - 0.1, 'caramel',
                    P([('texture13', 13.0), ('texture10', 6.0), ('texture43', 5.0)], S('A5') - 0.1, tc, [c1 - 0.1, c2 - 0.1, c3 - 0.1], PANEL3),
                    trans='dissolve', name='black_cream_choc'))
    sc.append(Scene(tc - 0.1, S('A6') - 0.1, None, [FS('cableknit2', 0.8, tc - 0.1, S('A6'))], trans='dissolve', name='reads_luxurious'))
    sc.append(Scene(S('A6') - 0.1, E('A6') + 0.45, 'white', [], logo=False, trans='dissolve', out_white=0.0))
    sc[-1].layers = [Text('$30 textured knit', 'script', 104, INK, W / 2, 380, Wd('A6', 'textured') - 0.6, E('A6') + 0.45, wdur=0.8, fout=0),
                     Text('looks richer than', 'serif', 44, GREY, W / 2, 550, Wd('A6', 'expensive') - 0.4, E('A6') + 0.45, wdur=0.5, fout=0),
                     Text('$300 flat basic', 'serif', 60, GREY, W / 2, 640, Wd('A6', 'flat') - 0.4, E('A6') + 0.45, wdur=0.5, fout=0)]
    sc[-1].name = 'price_card'; sc[-1].out_white = 0.0

    # ---------- 2. CRAFTSMANSHIP ----------
    sc.append(card(2, 'Visible Craftsmanship', E('A6') + 0.45, E('B1') + 0.45))
    t0 = E('B1') + 0.45; ts_ = Wd('B2', 'stitching')
    sc.append(Scene(t0, ts_ - 0.1, None, [FS('blazerbutton2', 4.5, t0, ts_)], name='details_eye'))
    d1, d2, d3 = Wd('B2', 'stitching'), Wd('B2', 'drape'), Wd('B2', 'buttons')
    sc.append(Scene(ts_ - 0.1, S('B3') - 0.1, 'caramel',
                    P([('blazerbutton2', 0.4), ('blazerbutton26', 15.0), ('tortoise3', 0.5)], ts_ - 0.1, S('B3'), [d1 - 0.1, d2 - 0.1, d3 - 0.1], PANEL3) +
                    labels(['STITCHING', 'DRAPE', 'BUTTONS'], [d1 - 0.1, d2 - 0.1, d3 - 0.1], PANEL3, S('B3')), trans='cut', name='stitch_drape_buttons'))
    sc.append(rsplit('over50walk33', 15.0, S('B3') - 0.1, S('B4') - 0.1, [('It often isn\'t the fabric.', 'serif', 54, S('B3') + 0.2),
                                                                        ('It\'s the buttons.', 'script', 110, Wd('B3', 'buttons') - 0.3)], name='its_buttons'))
    tsw = Wd('B4', 'tortoise')
    sc.append(Scene(S('B4') - 0.1, tsw - 0.1, None, [FS('tortoise36', 0.2, S('B4') - 0.1, tsw)], trans='dissolve', name='coat_you_own'))
    b1, b2, b3 = Wd('B4', 'tortoise'), Wd('B4', 'horn'), Wd('B4', 'gold')
    sc.append(Scene(tsw - 0.1, S('B5') - 0.1, 'caramel',
                    P([('tortoise3', 2.2), ('tortoise0', 0.0), ('blazerbutton7', 1.0)], tsw - 0.1, S('B5'), [b1 - 0.1, b2 - 0.1, b3 - 0.1], PANEL3) +
                    labels(['TORTOISESHELL', 'HORN', 'BRUSHED GOLD'], [b1 - 0.1, b2 - 0.1, b3 - 0.1], PANEL3, S('B5')), trans='cut', name='buttons'))
    tsu = Wd('B5', 'suddenly')
    sc.append(Scene(S('B5') - 0.1, tsu - 0.1, None, [FS('tailor45', 0.5, S('B5') - 0.1, tsu)], trans='dissolve', name='swap_buttons'))
    sc.append(Scene(tsu - 0.1, S('B6') - 0.1, None, [FS('ivorycamel5', 1.8, tsu - 0.1, S('B6'))], trans='dissolve', name='custom_made'))
    s1, s2, s3 = Wd('B6', 'seams'), Wd('B6', 'cuffs'), Wd('B6', 'pleats')
    tw_ = Wd('B6', 'whispers')
    sc.append(Scene(S('B6') - 0.1, tw_ - 0.6, 'caramel',
                    P([('blazerbutton26', 4.0), ('tailor45', 5.0), ('pleats6', 1.0)], S('B6') - 0.1, tw_ - 0.5, [s1 - 0.1, s2 - 0.1, s3 - 0.1], PANEL3,
                      [None, None, (0, 300, 720, 980)]) +
                    labels(['SEAMS', 'CUFFS', 'PLEATS'], [s1 - 0.1, s2 - 0.1, s3 - 0.1], PANEL3, tw_ - 0.5), trans='dissolve', name='seams_cuffs_pleats'))
    sc.append(rsplit('blazerbutton26', 1.0, tw_ - 0.6, E('B6') + 0.45, [('True elegance', 'serif', 56, tw_ - 0.6), ('whispers in the details.', 'script', 92, tw_ - 0.2)],
                     out_white=0.5, name='whispers'))

    # ---------- 3. COLOUR ----------
    sc.append(card(3, 'Rich, Grounded Colour', E('B6') + 0.45, E('C1') + 0.45))
    t0 = E('C1') + 0.45
    n1, n2, n3, n4 = Wd('C2', 'ivory'), Wd('C2', 'camel'), Wd('C2', 'navy'), Wd('C2', 'black')
    tp = Wd('C2', 'pale')
    sc.append(Scene(t0, tp - 0.1, 'caramel',
                    P([('whitecream25', 0.4), ('ivorycamel5', 6.0), ('whitenavy5', 3.5), ('pleats6', 5.2)], t0, tp, [n1 - 0.1, n2 - 0.1, n3 - 0.1, n4 - 0.1], P4) +
                    labels(['IVORY', 'CAMEL', 'NAVY', 'BLACK'], [n1 - 0.1, n2 - 0.1, n3 - 0.1, n4 - 0.1], P4, tp), trans='cut', name='neutrals'))
    sc.append(rsplit('ivorycamel43', 12.0, tp - 0.1, S('C3') - 0.1, [('Head-to-toe pale beige', 'serif', 54, tp), ('can wash you out.', 'script', 92, Wd('C2', 'wash') - 0.2)],
                     name='pale_beige'))
    sc.append(white_quote([('Don\'t erase colour.', 'serif', 56, S('C3') + 0.2),
                           ('Deepen it.', 'script', 130, Wd('C3', 'deepening') - 0.5)], S('C3') - 0.1, Wd('C3', 'anchoring') + 0.1, trans='dissolve'))
    tby = Wd('C3', 'anchoring') + 0.1
    sc.append(rsplit('plum29', 4.3, tby, S('C4') - 0.1, [('Anchor your neutrals', 'serif', 54, tby + 0.1),
                                                          ('with one rich shade.', 'script', 92, Wd('C3', 'rich') - 0.2)],
                     side='white', name='anchor_rich'))
    q1, q2, q3, q4 = Wd('C4', 'plum'), Wd('C4', 'forest'), Wd('C4', 'espresso'), Wd('C4', 'cherry')
    qs = [q1 - 0.1, q2 - 0.1, q3 - 0.1, q4 - 0.1]
    sc.append(Scene(S('C4') - 0.1, S('C5') - 0.1, 'caramel',
                    P([('plumgrey0', 24.0, 0.82), ('texture7', 10.0), ('texture1', 7.5), ('redjeans25', 3.0)], S('C4') - 0.1, S('C5'), qs, P4) +
                    labels(['PLUM & CHARCOAL', 'FOREST & CAMEL', 'ESPRESSO & IVORY', 'CHERRY & INDIGO'], qs, P4, S('C5')), trans='dissolve', name='colour_pairs'))
    tk = Wd('C5', 'burgundy')
    sc.append(Scene(S('C5') - 0.1, tk - 0.1, None, [FS('tortoise23', 7.5, S('C5') - 0.1, tk)], trans='dissolve', name='keep_neutrals'))
    r1, r2, r3 = Wd('C5', 'burgundy'), Wd('C5', 'green'), Wd('C5', 'chocolate')
    sc.append(Scene(tk - 0.1, E('C5') + 0.45, 'caramel',
                    P([('cherryindigo20', 6.0), ('texture7', 6.0), ('burgundybag16', 2.6)], tk - 0.1, E('C5') + 0.5, [r1 - 0.1, r2 - 0.1, r3 - 0.1], PANEL3) +
                    labels(['A DEEP SWEATER', 'A GREEN PIECE', 'A RICH BAG'], [r1 - 0.1, r2 - 0.1, r3 - 0.1], PANEL3, E('C5') + 0.5),
                    trans='dissolve', out_white=0.5, name='one_rich_piece'))

    # ---------- 4. WAIST & ONE-THIRD RULE ----------
    sc.append(card(4, 'The One-Third Rule', E('C5') + 0.45, E('D1') + 0.45))
    t0 = E('D1') + 0.45
    o1, o2 = Wd('D2', 'blazers'), Wd('D2', 'sweaters')
    sc.append(Scene(t0, S('D3') - 0.1, 'caramel',
                    P([('boxy9', 0.4), ('boxy22', 0.5), ('tuck39', 0.5)], t0, S('D3'), [t0 + 0.1, o1 - 0.1, o2 - 0.1], PANEL3,
                      [None, None, (0, 330, 720, 950)]), trans='cut', name='oversized'))
    sc.append(Scene(S('D3') - 0.1, S('D4') - 0.1, None, [FS('over50walk3', 9.5, S('D3') - 0.1, S('D4'), speed=0.8)], trans='dissolve', name='hides_shape'))
    tf = Wd('D5', 'middle') + 0.5
    sc.append(white_quote([('If you remember only one trick,', 'serif', 54, S('D4')), ('make it this one.', 'script', 100, Wd('D4', 'make') - 0.2)],
                          S('D4') - 0.1, S('D5') - 0.1, trans='dissolve'))
    sc.append(Scene(S('D5') - 0.1, tf, 'white', [Text('top and bottom', 'serif', 54, INK, W / 2, 400, S('D5') + 0.2, tf, wdur=0.5, fout=0),
                                                Text('split down the middle', 'script', 100, INK, W / 2, 480, Wd('D5', 'split') - 0.2, tf, wdur=0.7, fout=0)],
                    logo=False, trans='dissolve', name='split_middle'))
    tR = Wd('D6', 'instead') - 0.1
    sc.append(compare(('tuck4', 0.4, dict(crop=(0, 300, 720, 980), hold=1.8, zoom=0.07, zfocus=(0.5, 0.79))), ('tuck4', 6.6, dict(crop=(0, 300, 720, 980), hold=2.6, zoom=0.05, zfocus=(0.5, 0.69))),
                      'fifty-fifty', 'one-third, two-thirds', tf, S('D7') - 0.1, tR, name='rule_compare',
                      lines=[('L', 0.79, Wd('D5', 'middle') - 0.2, True, ''), ('R', 0.69, Wd('D6', 'third') - 0.2, False, '')]))
    sc[-1].layers[1].t0 = tR; sc[-1].layers[3].t0 = tR + 0.2
    tie, card_ = Wd('D7', 'tie'), Wd('D7', 'cardigan')
    sc.append(Scene(S('D7') - 0.1, S('D8') - 0.1, 'caramel',
                    P([('tuck31', 6.0), ('beltcoat18', 14.0), ('cardigan13', 6.0)], S('D7') - 0.1, S('D8'), [S('D7') + 0.3, tie - 0.1, card_ - 0.1], PANEL3,
                      [None, (0, 0, 720, 1050), None]) +
                    labels(['TUCK', 'BELT', 'CROP'], [S('D7') + 0.3, tie - 0.1, card_ - 0.1], PANEL3, S('D8')), trans='dissolve', name='tuck_belt_crop'))
    sc.append(Scene(S('D8') - 0.1, S('D9') - 0.1, None, [FS('cardigan13', 2.0, S('D8') - 0.1, S('D9'))], trans='dissolve', name='longer_legs'))
    tj = Wd('D9', 'pair')
    sc.append(Scene(S('D9') - 0.1, E('D9') + 0.45, 'caramel',
                    P([('midi3', 1.0), ('cableknit2', 9.0)], S('D9') - 0.1, E('D9') + 0.5, [S('D9') + 0.2, tj - 0.1], PANEL2),
                    trans='dissolve', out_white=0.5, name='midi'))

    # ---------- 5. HEIRLOOM ----------
    sc.append(card(5, 'One Heirloom Piece', E('D9') + 0.45, E('E1') + 0.45))
    t0 = E('E1') + 0.45; tpz = Wd('E2', 'personal')
    tm2 = (t0 + tpz - 1.5) / 2
    sc.append(Scene(t0, tm2, None, [FS('earring29', 0.0, t0, tm2 + 0.1)], name='mini_earrings'))
    sc.append(Scene(tm2, tpz - 1.5, None, [FS('goldjewelry21', 0.5, tm2, tpz - 1.4)], trans='dissolve', name='mini_chains'))
    sc.append(Scene(tpz - 1.5, S('E3') - 0.1, None, [FS('silver29', 1.5, tpz - 1.5, S('E3'))], trans='dissolve', name='personal_piece'))
    e1, e2, e3, e4 = Wd('E3', 'brooch'), Wd('E3', 'scarf'), Wd('E3', 'watch'), Wd('E3', 'pearls')
    sc.append(Scene(S('E3') - 0.1, S('E4') - 0.1, 'caramel',
                    P([('brooch25', 2.0), ('scarfbag3', 0.8), ('twotone0', 4.8), ('pearls1', 0.4)], S('E3') - 0.1, S('E4'),
                      [e1 - 0.1, e2 - 0.1, e3 - 0.1, e4 - 0.1], P4) +
                    labels(['BROOCH', 'SILK SCARF', 'WATCH', 'PEARLS'], [e1 - 0.1, e2 - 0.1, e3 - 0.1, e4 - 0.1], P4, S('E4')), trans='dissolve', name='heirlooms'))
    sc.append(rsplit('silver29', 8.0, S('E4') - 0.1, S('E5') - 0.1, [('Keep the outfit calm.', 'serif', 54, S('E4')),
                                                                    ('Let one piece speak.', 'script', 96, Wd('E4', 'focal') - 0.6)], name='restraint'))
    tst = Wd('E5', 'story')
    sc.append(Scene(S('E5') - 0.1, tst - 1.0, None, [FS('brooch6', 6.2, S('E5') - 0.1, S('E5') + 2.5, speed=0.36), FS('brooch6', 10.0, S('E5') + 2.4, tst - 0.9, speed=0.4)], trans='dissolve', name='vintage_brooch'))
    sc.append(rsplit('pearls20', 0.5, tst - 1.0, E('E5') + 0.45, [('When it has a story,', 'serif', 54, tst - 0.9),
                                                                 ('nobody wonders what it cost.', 'script', 84, Wd('E5', 'wonders') - 0.3)],
                     out_white=0.5, name='story'))

    # ---------- 6. TEMPERATURE ----------
    sc.append(card(6, 'Match Your Visual Temperature', E('E5') + 0.45, E('F1') + 0.45))
    t0 = E('F1') + 0.45; tmo = Wd('F2', 'most'); ttemp = Wd('F2', 'temperature')
    th = (t0 + tmo) / 2
    sc.append(Scene(t0, th, None, [FS('whitecream22', 0.4, t0, th)], name='white_cream'))
    sc.append(Scene(th, tmo - 0.1, None, [FS('whitecream8', 0.5, th, tmo)], trans='dissolve', name='white_cream2'))
    sc.append(Scene(tmo - 0.1, S('F3') - 0.1, 'white', [Text('It isn\'t the fit.', 'serif', 56, INK, W / 2, 400, tmo, S('F3') - 0.1, wdur=0.5, fout=0),
                                                       Text('It\'s the temperature.', 'script', 104, INK, W / 2, 480, ttemp - 0.4, S('F3') - 0.1, wdur=0.7, fout=0)],
                    logo=False, trans='dissolve', name='temperature'))
    sc.append(circles([('F4F8FF', 'COOL WHITE', S('F3') + 0.4), ('EFE0BE', 'WARM CREAM', Wd('F3', 'cream', 1) - 0.1)], S('F3') - 0.1, S('F4') - 0.1, name='clash'))
    sc[-1].layers.append(Text('undertones', 'caps', 46, INK, W / 2, 180, S('F3') + 0.2, S('F4') - 0.1, wdur=0.6, fout=0, tracking=12))
    sc[-1].layers.append(Text('a clash of undertones', 'script', 72, INK, W / 2, 790, Wd('F3', 'dull') - 0.3, S('F4') - 0.1, wdur=0.6, fout=0))
    tbr = Wd('F4', 'bright')
    sc.append(circles([('F3EADB', 'IVORY', min(Wd('F4', 'ivory') - 0.1, S('F4') + 0.3)), ('B98A5E', 'CAMEL', Wd('F4', 'camel') - 0.1), ('4A2E1F', 'CHOCOLATE', Wd('F4', 'chocolate') - 0.1)],
                      S('F4') - 0.1, tbr - 0.1, name='warm_set'))
    sc[-1].layers.append(Text('warm with warm', 'script', 80, INK, W / 2, 790, Wd('F4', 'together') - 0.3, tbr - 0.1, wdur=0.6, fout=0))
    sc.append(circles([('FFFFFF', 'BRIGHT WHITE', tbr), ('3A3D42', 'CHARCOAL', Wd('F4', 'charcoal') - 0.1), ('1F2A44', 'NAVY', Wd('F4', 'navy') - 0.1),
                       ('0E0E0E', 'BLACK', Wd('F4', 'black') - 0.1)], tbr - 0.1, S('F5') - 0.1, name='cool_set'))
    sc[-1].layers.append(Text('cool with cool', 'script', 80, INK, W / 2, 790, Wd('F4', 'cooler') - 0.3, S('F5') - 0.1, wdur=0.6, fout=0))
    tt2, tsv, tck = Wd('F5', 'two'), Wd('F5', 'silver'), Wd('F5', 'check')
    sc.append(Scene(S('F5') - 0.1, tt2 - 0.1, None, [FS('goldjewelry21', 7.0, S('F5') - 0.1, tt2)], trans='dissolve', name='hardware'))
    sc.append(Scene(tt2 - 0.1, tsv - 0.1, None, [FS('twotone0', 2.6, tt2 - 0.1, tsv)], trans='dissolve', name='two_tone'))
    sc.append(circles([('C9CDD2', 'SILVER', tsv), ('D4AF37', 'GOLD', Wd('F5', 'gold') - 0.1)], tsv - 0.1, tck - 0.6, name='metals'))
    sc[-1].layers.append(Text('can feel accidental', 'script', 76, INK, W / 2, 790, Wd('F5', 'accidental') - 0.4, tck - 0.6, wdur=0.6, fout=0))
    sc.append(Scene(tck - 0.6, E('F5') + 0.45, None, [FS('mirror12', 0.5, tck - 0.6, E('F5') + 0.5)], trans='dissolve', out_white=0.5, name='ten_second_check'))

    # ---------- 7. GROOMING ----------
    sc.append(card(7, 'Well-Rested Grooming', E('F5') + 0.45, E('G1') + 0.45))
    t0 = E('G1') + 0.45; tx = Wd('G2', 'truly')
    gl = [Text(w_, 'caps', 52, INK, W / 2, 260 + i * 110, Wd('G2', k_) - 0.1, tx - 0.4, wdur=0.5, fout=0, tracking=12)
          for i, (w_, k_) in enumerate([('HEAVY MAKEUP', 'heavy'), ('EXTREME NAILS', 'extreme'), ('STIFF HAIR', 'stiff')])]
    gl[0].t0 = min(gl[0].t0, t0 + 0.2)
    gl.append(Text('high effort, not effortless polish', 'script', 84, INK, W / 2, 640, Wd('G2', 'signal') - 0.2, tx - 0.4, wdur=0.8, fout=0))
    sc.append(Scene(t0, tx - 0.4, 'white', gl, logo=False, trans='cut', name='overdone'))
    sc.append(Scene(tx - 0.4, S('G3') - 0.1, None, [FS('freshface24', 0.5, tx - 0.4, S('G3'))], trans='dissolve', name='healthy_rested'))
    g1, g2, g3 = Wd('G3', 'hydrated'), Wd('G3', 'brushed'), Wd('G3', 'nails')
    sc.append(Scene(S('G3') - 0.1, S('G4') - 0.1, 'caramel',
                    P([('glowskin2', 0.0, 0.41), ('browgel46', 8.4, 0.6), ('milkynails4', 1.0)], S('G3') - 0.1, S('G4'), [g1 - 0.1, g2 - 0.1, g3 - 0.1], PANEL3) +
                    labels(['NATURAL SKIN', 'BRUSHED BROWS', 'CLEAN NAILS'], [g1 - 0.1, g2 - 0.1, g3 - 0.1], PANEL3, S('G4')), trans='dissolve', name='basics'))
    sc.append(Scene(S('G4') - 0.1, S('G5') - 0.1, 'caramel',
                    P([('lowbun3', 17.5), ('blowout11', 5.0)], S('G4') - 0.1, S('G5'), [S('G4'), Wd('G4', 'blowout') - 0.1], PANEL2), trans='dissolve', name='hair'))
    f1, f2, f3 = Wd('G5', 'shaver'), Wd('G5', 'steamer'), Wd('G5', 'lint')
    tq = Wd('G5', 'quiet')
    sc.append(Scene(S('G5') - 0.1, tq - 1.2, 'caramel',
                    P([('shaver45', 12.0), ('steamer5', 4.0), ('lintroller1', 0.5)], S('G5') - 0.1, tq - 1.1, [f1 - 0.1, f2 - 0.1, f3 - 0.1], PANEL3) +
                    labels(['FABRIC SHAVER', 'STEAMER', 'LINT ROLLER'], [f1 - 0.1, f2 - 0.1, f3 - 0.1], PANEL3, tq - 1.1), trans='dissolve', name='clothes_care'))
    sc.append(rsplit('cafe44', 0.8, tq - 1.2, E('G5') + 0.45, [('Caring for what you have', 'serif', 54, tq - 1.0),
                                                                    ('is a quiet form of self-respect.', 'script', 80, Wd('G5', 'respect') - 0.8)],
                     out_white=0.5, name='self_respect'))

    # ---------- 8. CALM ----------
    sc.append(card(8, 'Calm Presence', E('G5') + 0.45, E('I1') + 0.45))
    t0 = E('I1') + 0.45; tph, tcalm = Wd('I2', 'phone'), Wd('I2', 'calmness')
    sc.append(Scene(t0, tph + 0.4, None, [FS('phonerush9', 0.3, t0, tph + 0.5)], name='hurrying'))
    sc.append(Scene(tph + 0.4, tcalm - 0.4, None, [FS('phonerush12', 0.5, tph + 0.4, tcalm - 0.3)], trans='dissolve', name='phone'))
    sc.append(Scene(tcalm - 0.4, S('I3') - 0.1, None, [FS('cafe44', 9.5, tcalm - 0.4, S('I3'))], trans='dissolve', name='calm_luxury'))
    ta, tsd = Wd('I3', 'walk'), Wd('I3', 'shoulders')
    sc.append(Scene(S('I3') - 0.1, ta - 0.1, 'white', [Text('the two-second', 'serif', 56, INK, W / 2, 400, S('I3') + 0.15, ta - 0.1, wdur=0.5, fout=0),
                                                       Text('arrival pause', 'script', 120, INK, W / 2, 480, Wd('I3', 'arrival') - 0.2, ta - 0.1, wdur=0.7, fout=0)],
                    logo=False, trans='dissolve', name='arrival_title'))
    sc.append(Scene(ta - 0.1, tsd - 0.3, None, [FS('tortoise23', 0.3, ta - 0.1, tsd - 0.2)], trans='dissolve', name='walk_in'))
    sc.append(Scene(tsd - 0.3, S('I4') - 0.1, None, [FS('cafe27', 0.2, tsd - 0.3, S('I4'), speed=0.85)], trans='dissolve', name='breathe'))
    sc.append(swap_card([('"Sorry I\'m late."', '"Thank you for waiting."', S('I4') + 0.2, Wd('I4', 'thank') - 0.1),
                         ('"Sorry to bother you."', '"Do you have a quick moment?"', Wd('I4', 'sorry', 2) - 0.1, Wd('I4', 'quick') - 0.6)],
                        S('I4') - 0.1, S('I5') - 0.1, name='apology'))
    sc.append(Scene(S('I5') - 0.1, S('I6') - 0.1, None, [FS('cafe3', 4.0, S('I5') - 0.1, S('I6'))], trans='dissolve', name='same_warmth'))
    tch, tqc = Wd('I6', 'choosing'), Wd('I6', 'quiet')
    sc.append(Scene(S('I6') - 0.1, tch - 0.1, None, [FS('hookwalk36', 6.0, S('I6') - 0.1, tch, speed=0.85)], trans='dissolve', name='not_perfection'))
    sc.append(Scene(tch - 0.1, tqc - 0.3, None, [FS('whitenavy5', 12.0, tch - 0.1, tqc - 0.2)], trans='dissolve', name='intention'))
    sc.append(Scene(tqc - 0.3, E('I6') + 0.5, None, [FS('hookwalk33', 12.9, tqc - 0.3, E('I6') + 0.6)], trans='dissolve', name='quiet_confidence'))

    # ---------- ENDING ----------
    tn = Wd('Z1', 'neutrals')
    sc.append(Scene(E('I6') + 0.5, tn - 0.6, 'caramel',
                    P([('ivorycamel20', 0.5), ('texture43', 8.0), ('texture38', 4.0)], E('I6') + 0.5, tn - 0.5, [E('I6') + 0.6, Wd('Z1', 'shifts') - 0.1, Wd('Z1', 'number') - 0.1], PANEL3),
                    trans='dissolve', name='which_shift'))
    sc.append(Scene(tn - 0.6, S('Z2') - 0.1, None, [FS('texture10', 10.0, tn - 0.6, S('Z2'))], trans='dissolve', name='colour_texture'))
    tth = Wd('Z2', 'thank')
    sc.append(Scene(S('Z2') - 0.1, tth - 0.2, None, [FS('cafe40', 0.1, S('Z2') - 0.1, tth - 0.1, speed=0.56)], trans='dissolve', name='like_subscribe'))
    sc.append(Scene(tth - 0.2, E('Z2') + 0.5, None, [FS('cafe39', 3.0, tth - 0.2, tth + 2.8, speed=0.9), FS('cafe39', 7.4, tth + 2.7, E('Z2') + 0.6, speed=0.45)], trans='dissolve', name='goodbye'))
    sc.append(Scene(E('Z2') + 0.5, DUR, 'black', [UserLogo(E('Z2') + 0.5, DUR, width=470, fin=0.8, fout=0.8)], logo=False, trans='dissolve', tdur=0.8, name='outro'))
    for a, b in zip(sc, sc[1:]):
        assert b.t0 > a.t0, (a.name, b.name, a.t0, b.t0)
        a.t1 = b.t0
    import subprocess as _sp
    for s_ in sc:
        for L in s_.layers:
            if isinstance(L, Clip) and not L.hold:
                if L.key not in _DUR:
                    _DUR[L.key] = float(_sp.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{SRC}/{L.key}.mp4'],
                                                capture_output=True, text=True).stdout or 0)
                vis = min(L.t1, s_.t1) + 0.45 - max(L.t0, s_.t0); avail = _DUR[L.key] - 0.15 - L.tin
                if vis * L.speed > avail:
                    L.speed = max(0.4, avail / vis)
                    if vis * L.speed > avail: L.hold = avail
    return sc
_DUR = {}

if __name__ == '__main__':
    sc = build()
    for s in sc: print(f'{s.t0:7.2f}-{s.t1:7.2f} {s.t1-s.t0:5.2f} {s.name}')
    print(len(sc), 'scenes; duration', DUR)
