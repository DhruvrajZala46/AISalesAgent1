# edit.py - "4 Elegance Tips Every Classy Woman Should Know": every scene timed to the voice (beats.json / words.json).
# Layouts and motion are the ones measured on the channel's own videos (tools/lib.py): single centred panel, centred pair,
# full-bleed thirds, quote split / quote alone (serif + script), white number cards written on, a full-screen title,
# corner logo, black logo outro. One scene per script line; every clip appears ONCE in the whole video (checked below).
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

START = 0.0
CLIPS = []          # every clip used, in order (uniqueness check)

def K(spec):
    CLIPS.append(spec[0]); return spec

def at(k, word, n=1, pre=0.25):
    try: return Wd(k, word, n) - pre
    except KeyError: return S(k) - 0.1

def single(spec, t0, t1, name, grow=False, fout=0.0, extra=()):
    L = [C(K(spec), ONE, t0, t1, 'grow' if grow else 'top', adur=0.9 if grow else 0.4, fout=fout)]
    return Scene(t0, t1, 'caramel', L + list(extra), name=name)

def pair(specs, ts, t0, t1, name, fout=0.0):
    ts = [t0] + list(ts[1:])
    L = [C(K(sp), b, t, t1, 'top', adur=0.4, fout=fout) for sp, b, t in zip(specs, TWO, ts)]
    return Scene(t0, t1, 'caramel', L, name=name)

def thirds(specs, ts, t0, t1, name, fout=0.0):
    ts = [t0] + list(ts[1:])
    L = [C(K(sp), b, t, t1, 'top', adur=0.4, fout=fout) for sp, b, t in zip(specs, THREE, ts)]
    L += [Rect(hx('F3EDE6'), (639, 0, 2, H), ts[1], t1), Rect(hx('F3EDE6'), (1279, 0, 2, H), ts[2], t1)]
    return Scene(t0, t1, 'caramel', L, name=name)

def qsplit(spec, lines, t0, t1, name, fout=0.0, side='left'):
    box = INSET if side == 'left' else INSET_R
    L = [C(K(spec), box, t0, t1, 'fade', adur=0.4, fout=fout)]
    cx = (box[0] + box[2] + 1920) / 2 if side == 'left' else box[0] / 2
    L += quote_lines(lines, t1, cx=cx, size=74)   # measured on A 2:09 / B: the quote serif is about 1.4x what v1 used
    return Scene(t0, t1, 'caramel', L, name=name)

def qalone(lines, t0, t1, name):
    return Scene(t0, t1, 'caramel', quote_lines(lines, t1, size=84), name=name)   # A 1:01 'True elegance whispers'

def wcard(text, t0, t1, write_at, name, size=118):
    T = Text(text, 'card', size, INK, W / 2, 0, write_at, t1, wdur=1.2, fout=0.45, max_w=1600)
    w, h = T.size(); T.top = H / 2 - h / 2 - 6
    return Scene(t0, t1, 'white', [T], logo=False, name=name)

def point_break(prev, title, text, name):
    """measured: panels dissolve into the caramel (0.8 s), caramel turns white (0.5 s), the card text writes on (1.2 s)."""
    te = E(prev) + 0.35; tc = S(title) - 0.15
    return [Scene(te, tc, 'caramel', [], out_white=min(0.5, tc - te - 0.05), name=name + '_to_white'),
            wcard(text, tc, E(title) + 0.75, max(tc + 0.35, S(title) + 0.05), name)]

SER, SCR = 'serif', 'script'

def build():
    CLIPS.clear(); sc = []
    # ---------------- HOOK (moving at 0:00) ----------------
    sc.append(single(('tailored48', 0.5), 0.0, S('s1') - 0.1, 'met_a_woman', grow=True))
    sc.append(thirds([('whitewalk29', 5.0), ('whitewalk37', 0.5), ('elegwalk13', 0.3)],
                     [0, at('s1', 'trying'), at('s1', 'polished')], S('s1') - 0.1, S('s2') - 0.1, 'not_flashy'))
    sc.append(single(('oldmoney43', 0.3), S('s2') - 0.1, S('s3') - 0.1, 'not_one_big_thing'))
    sc.append(single(('handcream43', 2.0), S('s3') - 0.1, S('s4') - 0.2, 'small_habits'))
    t0, t1 = S('s4') - 0.2, S('s6') - 0.1      # title over the clip (B 0:18); a vertical source is shown sharp over its own blurred copy
    T1 = Text('Welcome to', 'serif', 40, WHITE, W / 2, 400, t0 + 0.3, t1, wdur=0.4, fout=0.4, shadow=True, fade_in=True)
    T2 = Text('The Classy Elegance', 'script', 104, WHITE, W / 2, 452, S('s4') + 0.5, t1, wdur=0.9, fout=0.4, shadow=True, max_w=1500)
    sc.append(Scene(t0, t1, None, [Clip(V(K(('coffeecafe20', 1.4))[0]), 1.4, t0, t1, None, 'fitblur', None, 'none'), Dim(0.22, t0, t1), T1, T2], trans='cut', name='welcome'))
    tsimple = at('s6', 'simple', pre=0.6)
    sc.append(wcard('4 Elegance Tips', S('s6') - 0.1, tsimple, S('s6') + 0.5, 'card_intro'))
    sc.append(pair([('slitskirt36', 0.3), ('creamlook26', 0.3)], [0, at('s6', 'age')], tsimple, S('s7') - 0.1, 'any_age'))
    sc.append(single(('gettingready40', 1.0), S('s7') - 0.1, E('s8') + 0.35, 'lets_start', fout=0.8))
    # ---------------- 1. NUDE, SHORT NAILS ----------------
    sc += point_break('s8', 's9', '1. Nude, Short Nails', 'card1')
    sc.append(single(('milkynails17', 0.3), E('s9') + 0.75, S('s11') - 0.1, 'hands_on_show', grow=True))
    sc.append(thirds([('handscoffee2', 0.0, 0.78), ('phonescroll9', 2.0), ('talkhands1', 2.0)],
                     [0, at('s11', 'phone'), at('s11', 'talk')], S('s11') - 0.1, S('s12') - 0.1, 'coffee_phone_talk'))
    sc[-1].layers[2].crop = (0, 560, 640, 576)   # talkhands1: the talking hands sit in the lower half of the frame
    sc.append(qsplit(('nudenails30', 15.0), [([('not ', SER), ('perfect', SCR), (' hands', SER)], S('s12') + 0.2),
                                              ([('just hands that look ', SER), ('cared for', SCR)], S('s13') + 0.2)],
                     S('s12') - 0.1, S('s14') - 0.1, 'cared_for'))
    sc.append(single(('gelmani38', 4.0), S('s14') - 0.1, S('s15') - 0.1, 'short_clean_nail'))
    sc.append(thirds([('nudenails43', 20.0), ('milkynails39', 1.0), ('beigenails29', 1.0)],
                     [0, at('s15', 'milky'), at('s15', 'beige')], S('s15') - 0.1, S('s16') - 0.1, 'nude_milky_beige'))
    sc.append(single(('milkynails35', 0.3), S('s16') - 0.1, S('s18') - 0.1, 'tidy_effortless'))
    sc.append(pair([('beigenails46', 1.0), ('nudenails13', 22.6, 0.75)], [0, at('s18', 'barely')], S('s18') - 0.1, S('s19') - 0.1, 'forgiving'))
    sc.append(pair([('nailart39', 8.0), ('nailart19', 60.0)], [0, at('s19', 'busy')], S('s19') - 0.1, S('s20') - 0.1, 'no_extensions'))
    tk = at('s20', 'keep', 1)
    sc.append(pair([('filingnail41', 0.3), ('cuticlepush22', 22.0)], [0, at('s20', 'push')], S('s20') - 0.1, tk, 'file_and_cuticles'))
    sc.append(single(('cuticleoil20', 12.9, 0.53), tk, S('s21') - 0.1, 'cuticle_oil'))
    sc.append(single(('gelmani16', 1.5), S('s21') - 0.1, S('s22') - 0.1, 'gel_manicure'))
    sc.append(single(('nudenails46', 13.0), S('s22') - 0.1, S('s23') - 0.1, 'shorter_natural'))
    sc.append(pair([('rednails37', 0.5), ('rednails6', 0.3)], [0, at('s23', 'classic')], S('s23') - 0.1, S('s24') - 0.1, 'classic_red'))
    sc.append(single(('rednails12', 1.0), S('s24') - 0.1, S('s25') - 0.1, 'short_and_neat'))
    sc.append(qsplit(('milkynails6', 0.5), [([('so ', SER), ('pretty', SCR)], S('s25')),
                                             ([('the most elegant manicure', SER)], S('s26') + 0.3),
                                             ([("looks like you didn't ", SER), ('even try', SCR)], at('s26', 'looks'))],
                     S('s25') - 0.1, E('s26') + 0.35, 'didnt_try', fout=0.8))
    # ---------------- 2. DRESS MODESTLY ----------------
    sc += point_break('s26', 's27', '2. Dress Modestly', 'card2')
    sc.append(single(('knitdress35', 8.0), E('s27') + 0.75, S('s30') - 0.1, 'lets_be_honest', grow=True))
    sc.append(pair([('knitdress0', 0.5), ('modestoutfit29', 9.0)], [0, at('s30', 'following')], S('s30') - 0.1, S('s31') - 0.1, 'not_hiding'))
    sc.append(single(('modestoutfit36', 2.0), S('s31') - 0.1, S('s32') - 0.1, 'what_you_reveal'))
    sc.append(single(('tailored3', 0.3), S('s32') - 0.1, S('s33') - 0.1, 'women_you_admire'))
    sc.append(single(('tailored47', 1.5), S('s33') - 0.1, S('s34') - 0.1, 'no_attention'))
    sc.append(thirds([('knitdress21', 0.5), ('necklinedress3', 1.0), ('slitskirt44', 3.5)],
                     [0, at('s34', 'neckline'), at('s34', 'slit')], S('s34') - 0.1, S('s35') - 0.1, 'skims_neckline_slit'))
    sc.append(qsplit(('knitdress23', 15.0), [([('a quiet ', SER), ('confidence', SCR)], S('s35') + 0.2),
                                              ([('in leaving something', SER)], at('s35', 'leaving')),
                                              ([('to the ', SER), ('imagination', SCR)], at('s35', 'imagination', pre=0.4))],
                     S('s35') - 0.1, S('s36') - 0.1, 'quiet_confidence'))
    sc.append(qalone([([("Here's a simple rule I love", SER)], S('s36') + 0.1),
                      ([('show ', SER), ('one thing', SCR), (' at a time', SER)], S('s37') + 0.05)], S('s36') - 0.1, S('s38') - 0.1, 'one_thing'))
    sc.append(pair([('skirtknit12', 5.0), ('modestoutfit39', 1.0)], [0, at('s38', 'soft')], S('s38') - 0.1, S('s39') - 0.1, 'skirt_and_knit'))
    sc.append(pair([('offshoulder4', 1.0), ('offshoulder14', 0.2, 0.75)], [0, at('s39', 'pair')], S('s39') - 0.1, S('s40') - 0.1, 'off_shoulder'))
    sc.append(single(('offshoulder19', 1.0), S('s40') - 0.1, S('s41') - 0.1, 'one_focal_point'))
    sc.append(single(('offshoulder16', 9.0), S('s41') - 0.1, S('s42') - 0.1, 'too_much'))
    sc.append(single(('tailored0', 2.0), S('s42') - 0.1, S('s43') - 0.1, 'fit_matters'))
    sc.append(pair([('tailored42', 8.0), ('whitewalk20', 7.0, 0.8)], [0, at('s43', 'expensive')], S('s43') - 0.1, S('s44') - 0.1, 'fits_well'))
    sc.append(qalone([([('the easiest trick of all', SER)], S('s44') + 0.1),
                      ([('neutral colors & ', SER), ('monochrome', SCR)], S('s45'))], S('s44') - 0.1, S('s46') - 0.1, 'monochrome'))
    ta = at('s46', 'attention', pre=0.5)
    sc.append(thirds([('gettingready15', 1.0), ('camelmono43', 0.3, 0.8), ('blackoutfit4', 2.5, 0.75)],
                     [0, at('s46', 'camel'), at('s46', 'black')], S('s46') - 0.1, ta, 'cream_camel_black'))
    sc.append(single(('blackdress24', 0.5), ta, S('s47') - 0.1, 'shape_and_fabric'))
    sc.append(qsplit(('elegwalk21', 0.1, 0.8), [([("true elegance isn't about", SER)], S('s47') + 0.2),
                                                  ([('how much you ', SER), ('show', SCR)], at('s47', 'much', pre=0.3)),
                                                  ([("it's how ", SER), ('confident', SCR), (' you feel', SER)], S('s48') + 0.2)],
                     S('s47') - 0.1, E('s48') + 0.35, 'confident', fout=0.8))
    # ---------------- 3. INTELLIGENCE IS BEAUTY ----------------
    sc += point_break('s48', 's49', '3. Intelligence Is Beauty', 'card3')
    sc.append(single(('readingbook47', 0.3, 0.7), E('s49') + 0.75, S('s51') - 0.1, 'my_favorite', grow=True))
    sc.append(single(('talkhands39', 2.0), S('s51') - 0.1, S('s52') - 0.1, 'the_way_she_spoke'))
    sc.append(pair([('dinnerfriends10', 0.8), ('handshake22', 0.3)], [0, at('s52', 'listened')], S('s52') - 0.1, S('s53') - 0.1, 'curiosity'))
    sc.append(single(('silverhair31', 18.0), S('s53') - 0.1, S('s54') - 0.1, 'only_grows'))
    sc.append(single(('readbed36', 1.0), S('s54') - 0.1, S('s55') - 0.1, 'reading'))
    sc.append(single(('readbed40', 0.5), S('s55') - 0.1, S('s56') - 0.1, 'nonfiction'))
    sc[-1].layers[0].crop = (0, 560, 720, 720)   # the open book and hands only; the laptop screen above is left out
    sc.append(single(('readingbook30', 1.0), S('s56') - 0.1, S('s57') - 0.1, 'wiser'))
    sc.append(qalone([([('The ', SER), ('7 Habits', SCR), (' of', SER)], at('s57', 'seven', pre=0.3)),
                      ([('Highly Effective People', SER)], at('s57', 'highly', pre=0.2)),
                      ([('a ', SER), ('classic', SCR), (' for a reason', SER)], at('s57', 'classic', pre=0.3))], S('s57') - 0.1, S('s59') - 0.1, 'seven_habits'))
    sc.append(thirds([('handscoffee23', 0.3, 0.78), ('bookbag17', 0.3, 0.6), ('readbed15', 7.5, 0.9)],
                     [0, at('s59', 'handbag'), at('s59', 'bed')], S('s59') - 0.1, S('s60') - 0.1, 'coffee_bag_bed'))
    sc.append(single(('coffeecafe16', 0.3), S('s60') - 0.1, S('s61') - 0.1, 'something_to_talk_about'))
    sc.append(single(('dinnerfriends37', 8.0), S('s61') - 0.1, S('s62') - 0.1, 'at_a_dinner'))
    sc.append(qalone([([('a beautiful outfit gets ', SER), ('noticed', SCR)], S('s62') + 0.1),
                      ([('a beautiful mind is ', SER), ('remembered', SCR)], at('s62', 'mind', pre=0.6))], S('s62') - 0.1, E('s62') + 0.35, 'beautiful_mind'))
    # ---------------- 4. KEEP YOUR HAIR NEAT ----------------
    sc += point_break('s62', 's63', '4. Keep Your Hair Neat', 'card4')
    sc.append(single(('neathair8', 17.6), E('s63') + 0.75, S('s65') - 0.1, 'frames_your_face', grow=True))
    sc.append(single(('calendar0', 1.0), S('s65') - 0.1, S('s67') - 0.1, 'salon_pushed_back'))
    sc.append(single(('splitends26', 1.0), S('s67') - 0.1, S('s68') - 0.1, 'split_ends'))
    sc.append(pair([('blowdry23', 1.0), ('blowdry9', 3.0)], [0, at('s70', 'consistency')], S('s68') - 0.1, S('s71') - 0.1, 'consistency'))
    sc.append(single(('salontrim16', 1.0), S('s71') - 0.1, S('s72') - 0.1, 'small_trim'))
    sc.append(single(('haircut21', 10.0), S('s72') - 0.1, S('s73') - 0.1, 'healthy_ends'))
    sc.append(pair([('haircolor17', 0.3), ('haircolor10', 1.0)], [0, at('s73', 'regrowth')], S('s73') - 0.1, S('s74') - 0.1, 'close_shade'))
    sc.append(single(('rootspray18', 1.6), S('s74') - 0.1, S('s75') - 0.1, 'root_touch_up'))
    sc.append(pair([('silverhair29', 0.5), ('silverhair37', 18.0)], [0, at('s75', 'incredibly')], S('s75') - 0.1, S('s76') - 0.1, 'natural_silver'))
    sc.append(pair([('hairgloss11', 5.5), ('purpleshampoo47', 0.5)], [0, at('s76', 'purple')], S('s76') - 0.1, S('s77') - 0.1, 'gloss_purple'))
    sc.append(pair([('sleekpony22', 2.0), ('lowbun6', 30.0)], [0, at('s77', 'bun')], S('s77') - 0.1, S('s78') - 0.1, 'pony_and_bun'))
    sc.append(pair([('rosemaryoil48', 2.0), ('rosemaryoil46', 0.9)], [0, at('s78', 'massaged')], S('s78') - 0.1, S('s79') - 0.1, 'rosemary_oil'))
    sc.append(pair([('patchwrist26', 13.6), ('dermascalp4', 1.8)], [0, at('s79', 'dermatologist')], S('s79') - 0.1, S('s80') - 0.1, 'patch_test'))
    sc[-1].layers[1].crop = (0, 0, 720, 1000)   # the scope's stand carries a brand name at the bottom
    sc.append(qsplit(('neathair42', 14.0), [([("neat hair doesn't need", SER)], S('s80') + 0.2),
                                             ([('to be ', SER), ('perfect', SCR)], at('s80', 'perfect', pre=0.5)),
                                             ([('it just needs to look ', SER), ('loved', SCR)], S('s81') + 0.1)],
                     S('s80') - 0.1, E('s81') + 0.35, 'look_loved', fout=0.8))
    # ---------------- REMEMBER THIS + OUTRO ----------------
    sc += point_break('s81', 's82', 'Remember this', 'card_remember')
    sc.append(single(('windowcalm19', 2.0), E('s82') + 0.75, S('s85') - 0.1, 'grain_of_salt', grow=True))
    sc.append(pair([('brightnails36', 5.0), ('modestdress12', 0.5)], [0, at('s85', 'dress')], S('s85') - 0.1, S('s86') - 0.1, 'makes_you_smile'))
    sc.append(qalone([([('Elegance', SCR), (" isn't about following rules", SER)], S('s86') + 0.1),
                      ([("it's about ", SER), ('knowing yourself', SCR)], S('s87') + 0.1)], S('s86') - 0.1, S('s88') - 0.1, 'knowing_yourself'))
    tm = at('s88', 'mind')
    sc.append(pair([('milkynails47', 5.0), ('knitdress25', 5.0)], [0, at('s88', 'outfits')], S('s88') - 0.1, tm, 'recap_1'))
    sc.append(pair([('readbed20', 1.0), ('neathair22', 3.2)], [0, at('s88', 'hair')], tm, S('s89') - 0.1, 'recap_2'))
    sc.append(single(('phonescroll13', 0.3, 0.55), S('s89') - 0.1, S('s90') - 0.1, 'comments'))
    sc.append(single(('handscoffee42', 0.0, 0.85), S('s90') - 0.1, S('s92') - 0.1, 'part_two'))
    sc.append(single(('windowcalm26', 0.0), S('s92') - 0.1, S('s94') - 0.1, 'thank_you', grow=True))
    sc.append(single(('handscoffee12', 0.0), S('s94') - 0.1, E('s96') + 0.5, 'bye'))
    sc.append(Scene(E('s96') + 0.5, DUR, 'black', [UserLogo(E('s96') + 0.5, DUR, width=470, fin=0.8, fout=0.8)], logo=False, trans='dissolve', tdur=0.8, name='outro'))
    dup = sorted({c for c in CLIPS if CLIPS.count(c) > 1})
    assert not dup, f'clip used twice: {dup}'
    for a, b in zip(sc, sc[1:]): assert abs(a.t1 - b.t0) < 1e-6, (a.name, a.t1, b.name, b.t0)
    return sc

if __name__ == '__main__':
    s = build(); print(len(s), 'scenes,', len(CLIPS), 'clips, all unique; ends', s[-1].t1)
