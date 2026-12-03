# edit.py - "10 Habits I Quit That Made Me More Elegant": every scene timed to the voice (beats.json / words.json).
# Layouts and motion measured on the channel's own videos (tools/lib.py), including the newest reference
# "7 Things Elegant Ladies Never Do in Public": "In Today's Video..." card, title over a clip (small top line + one
# serif/script line), white number cards written on, rounded inset + quote, five cards in a row, white split with a
# black quote, single / pair / thirds panels on the moving caramel. One scene per script line; every clip ONCE.
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

START = 0.0
CLIPS = []

def K(spec):
    CLIPS.append(spec[0]); return spec

def at(k, word, n=1, pre=0.25):
    try: return Wd(k, word, n) - pre
    except KeyError: return S(k) - 0.1

def single(spec, t0, t1, name, grow=False, fout=0.0):
    return Scene(t0, t1, 'caramel', [C(K(spec), ONE, t0, t1, 'grow' if grow else 'top', adur=0.9 if grow else 0.4, fout=fout)], name=name)

def pair(specs, ts, t0, t1, name, fout=0.0):
    ts = [t0] + list(ts[1:])
    return Scene(t0, t1, 'caramel', [C(K(sp), b, t, t1, 'top', adur=0.4, fout=fout) for sp, b, t in zip(specs, TWO, ts)], name=name)

def thirds(specs, ts, t0, t1, name, fout=0.0):
    ts = [t0] + list(ts[1:])
    L = [C(K(sp), b, t, t1, 'top', adur=0.4, fout=fout) for sp, b, t in zip(specs, THREE, ts)]
    L += [Rect(hx('F3EDE6'), (639, 0, 2, H), ts[1], t1), Rect(hx('F3EDE6'), (1279, 0, 2, H), ts[2], t1)]
    return Scene(t0, t1, 'caramel', L, name=name)

def qalone(lines, t0, t1, name, size=84):
    return Scene(t0, t1, 'caramel', quote_lines(lines, t1, size=size), name=name)

def rin(specs, cuts, lines, t0, t1, name, fout=0.0, size=66):
    return rinset([K(s) for s in specs], cuts, lines, t0, t1, name, fout=fout, size=size)

def fiv(specs, ts, t0, t1, name, fout=0.0):
    return five([K(s) for s in specs], ts, t0, t1, name, fout=fout)

def wsp(spec, lines, t0, t1, name, size=58):
    return wsplit(K(spec), lines, t0, t1, name, size=size)

def wcard(text, t0, t1, write_at, name, size=118):
    T = Text(text, 'card', size, INK, W / 2, 0, write_at, t1, wdur=1.2, fout=0.45, max_w=1600)
    w, h = T.size(); T.top = H / 2 - h / 2 - 6
    return Scene(t0, t1, 'white', [T], logo=False, name=name)

def point_break(prev, title, text, name):
    """measured: panels dissolve into the caramel, caramel turns white (0.5 s), the card text writes on (1.2 s)."""
    te = E(prev) + 0.35; tc = S(title) - 0.15
    return [Scene(te, tc, 'caramel', [], out_white=min(0.5, tc - te - 0.05), name=name + '_to_white'),
            wcard(text, tc, E(title) + 0.75, max(tc + 0.35, S(title) + 0.05), name)]

def title_scene(spec, t0, t1, name):
    """E 0:33: a clip under a small serif top line ("Episode 16") and the video title as one serif + script line."""
    T1 = Text('The Classy Elegance', 'serif', 40, WHITE, W / 2, 430, t0 + 0.3, t1, wdur=0.4, fout=0.4, shadow=True, fade_in=True)
    T2 = MixedText([('10 Habits I Quit That Made Me More ', 'serif'), ('Elegant', 'script')], 62, WHITE, W / 2, 470, t0 + 0.7, t1, wdur=1.0, fout=0.4)
    return Scene(t0, t1, None, [Clip(V(K(spec)[0]), spec[1], t0, t1, None, 'fitblur', None, 'none'), Dim(0.2, t0, t1), T1, T2], trans='cut', name=name)

SER, SCR = 'serif', 'script'
def ln(*parts): return [(t, SCR if i % 2 else SER) for i, t in enumerate(parts) if t]

def build():
    CLIPS.clear(); sc = []
    # ---------------- HOOK ----------------
    te = at('s0', 'elegant')
    sc.append(single(('youngold28', 0.3), 0.0, te, 'elegant_women', grow=True))
    sc.append(single(('cafecalm12', 0.3), te, S('s1') - 0.1, 'not_doing_more'))
    sc.append(single(('stretchbed35', 0.0, 0.5), S('s1') - 0.1, S('s2') - 0.1, 'doing_less'))
    sc.append(thirds([('bookcafe26', 11.8), ('slowwalk46', 0.3), ('teapeace15', 0.3)], [0, at('s2', 'rushing'), at('s2', 'drama')], S('s2') - 0.1, S('s3') - 0.1, 'less_x3'))
    sc.append(single(('blazerwalk20', 0.2), S('s3') - 0.1, S('s4') - 0.1, 'stand_out'))
    sc.append(single(('addjewel11', 2.0), S('s4') - 0.1, S('s5') - 0.1, 'something_you_add'))
    sc.append(thirds([('closetrack22', 3.0), ('skinroutine12', 0.5), ('handbag8', 0.5)], [0, at('s5', 'routine'), at('s5', 'bag')], S('s5') - 0.1, S('s6') - 0.1, 'wardrobe_routine_bag'))
    sc.append(single(('windowthink48', 0.3), S('s6') - 0.1, S('s7') - 0.1, 'biggest_changes'))
    sc.append(qalone([(ln('They came from the habits I ', 'quit'), S('s7'))], S('s7') - 0.1, S('s8') - 0.1, 'habits_i_quit'))
    tt = at('s8', 'sharing'); ta = at('s8', 'age')
    sc.append(today_card(S('s8') - 0.1, tt, 'in_today'))
    sc.append(single(('windowthink11', 0.3), tt, ta, 'ten_habits'))
    sc.append(pair([('olderelegant11', 0.3), ('youngold18', 0.3)], [0, at('s8', 'budget')], ta, S('s9') - 0.1, 'any_age'))
    sc.append(title_scene(('businesswoman49', 0.3), S('s9') - 0.1, E('s10') + 0.35, 'title'))
    # ---------------- 1. OVER-EXPLAINING ----------------
    sc += point_break('s10', 's11', '1. Over-explaining', 'card1')
    sc.append(single(('dinnertalk13', 0.3), E('s11') + 0.75, S('s13') - 0.1, 'questions_a_choice', grow=True))
    sc.append(single(('leaveparty9', 0.3), S('s13') - 0.1, S('s14') - 0.1, 'left_drinking_no'))
    sc.append(single(('hearttoheart7', 1.0), S('s14') - 0.1, S('s15') - 0.1, 'long_speech'))
    sc.append(rin([('aloneCafe38', 1.0)], [], [(ln("True elegance doesn't ", 'beg'), S('s16')), (ln('to be seen ', 'correctly'), at('s16', 'seen'))], S('s15') - 0.1, S('s17') - 0.1, 'beg_to_be_seen'))
    sc.append(qalone([(ln('Some people will ', 'understand', ' you'), S('s17') + 0.1), (ln('and some ', "won't"), at('s17', 'some', 2))], S('s17') - 0.1, S('s18') - 0.1, 'some_wont'))
    sc.append(wsp(('aloneCafe18', 0.5), [(ln('"That just works better ', 'for me', '"'), at('s19', 'that')), (ln('"I\'m happy with my ', 'choice', '"'), at('s19', 'happy'))], S('s18') - 0.1, S('s20') - 0.1, 'keep_it_simple'))
    sc.append(single(('teapeace16', 0.3), S('s20') - 0.1, S('s21') - 0.1, 'calm_full_stop'))
    sc.append(single(('businesswoman25', 0.5), S('s21') - 0.1, E('s21') + 0.35, 'most_certain', fout=0.8))
    # ---------------- 2. NEEDING VALIDATION ----------------
    sc += point_break('s21', 's22', '2. Needing Validation', 'card2')
    sc.append(single(('windowthink25', 0.3), E('s22') + 0.75, S('s24') - 0.1, 'took_longest', grow=True))
    sc.append(single(('mirrorselfie18', 0.5), S('s24') - 0.1, S('s25') - 0.1, 'performing'))
    sc.append(thirds([('laughfriends25', 0.3), ('laughfriends11', 5.0), ('friendsdinner37', 0.3)], [0, at('s25', 'agree'), at('s25', 'check')], S('s25') - 0.1, S('s26') - 0.1, 'laugh_agree_check'))
    sc.append(rin([('mirrorselfie11', 0.0, 0.95)], [], [(ln('the moment I finally ', 'liked'), at('s27', 'moment')), (ln('who I ', 'was'), at('s27', 'who'))], S('s26') - 0.1, S('s28') - 0.1, 'liked_who_i_was'))
    sc.append(qalone([(ln('Would I still do this'), S('s29')), (ln('if ', 'nobody', ' saw it?'), at('s29', 'nobody'))], S('s28') - 0.1, S('s30') - 0.1, 'nobody_saw'))
    sc.append(thirds([('mirrorselfie38', 0.3), ('postphoto35', 0.3), ('calmtalk21', 10.2)], [0, at('s30', 'post'), at('s30', 'say')], S('s30') - 0.1, S('s31') - 0.1, 'wear_post_say'))
    sc.append(pair([('lipstickmirror14', 0.3), ('applause5', 1.0)], [0, S('s32')], S('s31') - 0.1, S('s33') - 0.1, 'for_you_applause'))
    sc.append(single(('lipstickmirror48', 0.0, 0.76), S('s33') - 0.1, S('s34') - 0.1, 'compliment_first'))
    tb = at('s34', 'because')
    sc.append(wsp(('handsflowers5', 0.3), [(ln('"I handled ', 'that well', '."'), S('s34') + 0.1), (ln('"I look ', 'lovely', ' today."'), at('s34', 'look'))], S('s34') - 0.1, tb, 'handled_lovely'))
    sc.append(single(('skincareglow44', 3.0), tb, E('s34') + 0.35, 'from_within', fout=0.8))
    # ---------------- 3. INCONSISTENT PEOPLE ----------------
    sc += point_break('s34', 's35', '3. Inconsistent People', 'card3')
    sc.append(pair([('hugfriend5', 0.2), ('eveningwalk31', 0.5)], [0, at('s37', 'gone')], E('s35') + 0.75, S('s38') - 0.1, 'warm_gone'))
    sc.append(pair([('phonetext47', 0.5), ('textinghands42', 0.0, 0.85)], [0, at('s38', 'always')], S('s38') - 0.1, S('s39') - 0.1, 'cancel_reply'))
    sc.append(single(('confidentwalk46', 0.3), S('s39') - 0.1, S('s40') - 0.1, 'walk_away'))
    sc.append(single(('calmtea42', 2.0), S('s40') - 0.1, S('s42') - 0.1, 'no_announcement'))
    sc.append(rin([('walkawayb43', 11.3)], [], [(ln('You simply stop ', 'chasing'), S('s42')), (ln('let their effort set the ', 'pace'), S('s43'))], S('s42') - 0.1, S('s44') - 0.1, 'stop_chasing'))
    sc.append(single(('typecomment9', 0.0, 0.88), S('s44') - 0.1, S('s45') - 0.1, 'still_kind'))
    sc.append(wsp(('plannerwrite2', 2.0, 0.95), [(ln('"So good to hear ', 'from you', '."'), S('s45') + 0.1), (ln('you no longer rearrange your ', 'week'), at('s45', 'rearrange'))], S('s45') - 0.1, S('s46') - 0.1, 'rearrange_week', size=52))
    sc.append(single(('friendsdinner18', 0.3), S('s46') - 0.1, S('s48') - 0.1, 'people_who_show_up'))
    sc.append(pair([('handsflowers16', 0.3), ('greetfriend43', 0.0)], [0, S('s49')], S('s48') - 0.1, E('s49') + 0.35, 'time_energy', fout=0.8))
    # ---------------- 4. RUSHING ----------------
    sc += point_break('s49', 's50', '4. Rushing', 'card4')
    t5 = [E('s50') + 0.75, at('s51', 'walk'), at('s51', 'dress'), at('s51', 'order'), at('s51', 'reply')]
    sc.append(fiv([('speakcalm19', 0.5), ('handbag19', 1.5), ('buttoncoat26', 2.4), ('coffeewait5', 2.4), ('closelaptop47', 0.3)], t5, E('s50') + 0.75, S('s52') - 0.1, 'speak_walk_dress_order_reply'))
    sc.append(pair([('outfitbed6', 0.1, 0.82), ('umbrellarain21', 0.2)], [0, at('s53', 'leave')], S('s52') - 0.1, S('s54') - 0.1, 'night_before_leave'))
    sc.append(single(('menuread12', 0.3), S('s54') - 0.1, S('s55') - 0.1, 'read_the_menu'))
    sc.append(single(('textinghands19', 0.3), S('s55') - 0.1, S('s56') - 0.1, 'reply_full_attention'))
    sc.append(pair([('slowwalk3', 0.3), ('arrivecalm43', 0.3)], [0, at('s56', 'arrive')], S('s56') - 0.1, S('s57') - 0.1, 'arrive_calm'))
    sc.append(qalone([(ln('Because elegance is never in a ', 'hurry'), S('s57'))], S('s57') - 0.1, E('s57') + 0.35, 'never_hurry'))
    # ---------------- 5. OVERSHARING ----------------
    sc += point_break('s57', 's58', '5. Oversharing', 'card5')
    sc.append(single(('tiredwoman26', 0.0, 0.92), E('s58') + 0.75, S('s61') - 0.1, 'something_hard', grow=True))
    sc.append(qalone([(ln("there's a difference between ", 'opening up'), at('s61', 'difference')), (ln('and handing your struggles to ', 'everyone'), at('s61', 'handing'))], S('s61') - 0.1, S('s62') - 0.1, 'everyone_you_meet', size=70))
    sc.append(single(('tiredwoman23', 0.3), S('s62') - 0.1, S('s63') - 0.1, 'drained'))
    sc.append(single(('coworkers3', 0.3), S('s63') - 0.1, S('s64') - 0.1, 'one_or_two'))
    sc.append(single(('smilemsg15', 0.3, 0.75), S('s64') - 0.1, S('s65') - 0.1, 'simple_answer'))
    sc.append(qalone([(ln('"Things are busy, but ', 'good', '."'), at('s65', 'things')), (ln('"How are ', 'you', '?"'), at('s65', 'how')), (ln("It's about protecting your ", 'peace'), S('s67'))], S('s65') - 0.1, S('s68') - 0.1, 'busy_but_good_peace', size=70))
    sc.append(rin([('mysterious6', 0.3)], [], [(ln('a quiet ', 'power'), at('s68', 'quiet')), (ln("in a woman who doesn't narrate"), at('s68', 'woman')), (ln('every chapter of her ', 'life'), at('s68', 'every'))], S('s68') - 0.1, E('s68') + 0.35, 'quiet_power', size=58))
    # ---------------- 6. DRESSING FOR ATTENTION ----------------
    sc += point_break('s68', 's69', '6. Dressing for Attention', 'card6')
    sc.append(single(('dressedup11', 0.3), E('s69') + 0.75, S('s71') - 0.1, 'reaction', grow=True))
    sc.append(thirds([('complimentfriend3', 0.3), ('headsturn10', 0.3), ('postphoto12', 0.3)], [0, at('s71', 'looks'), at('s71', 'likes')], S('s71') - 0.1, S('s72') - 0.1, 'compliments_looks_likes'))
    sc.append(qalone([(ln('someone else decides'), at('s72', 'someone')), (ln('if you look ', 'good'), at('s72', 'look'))], S('s72') - 0.1, S('s73') - 0.1, 'someone_else_decides'))
    sc.append(rin([('closetrack32', 3.0)], [], [(ln('Do I feel like ', 'myself'), S('s74')), (ln('in this?'), at('s74', 'this'))], S('s73') - 0.1, S('s75') - 0.1, 'feel_like_myself'))
    sc.append(single(('mirrorsmilefit11', 0.0), S('s75') - 0.1, S('s76') - 0.1, 'it_stays'))
    sc.append(single(('closethang5', 0.0, 0.85), S('s76') - 0.1, S('s77') - 0.1, 'back_in_closet'))
    sc.append(qalone([(ln('confidence is the one thing ', 'everyone', ' notices'), at('s77', 'confidence')), (ln('and it goes with every ', 'outfit', ' you own'), S('s78'))], S('s77') - 0.1, E('s78') + 0.35, 'confidence', size=70))
    # ---------------- 7. COMPLAINING ----------------
    sc += point_break('s78', 's79', '7. Complaining', 'card7')
    sc.append(thirds([('rainwalk16', 8.0, 0.75), ('traffic18', 0.3), ('cafequeue46', 0.3)], [E('s79') + 0.75, at('s80', 'traffic'), at('s80', 'coffee')], E('s79') + 0.75, S('s81') - 0.1, 'weather_traffic_coffee'))
    sc.append(qalone([(ln('Complaining feels small in the moment'), S('s81') + 0.1), (ln('but it slowly colors ', 'everything'), at('s81', 'but'))], S('s81') - 0.1, S('s83') - 0.1, 'colors_everything', size=74))
    sc.append(single(('journal18', 0.3), S('s83') - 0.1, S('s85') - 0.1, 'grateful'))
    ta2 = at('s85', 'instead', 2); tb2 = at('s85', 'before')
    sc.append(Scene(S('s85') - 0.1, ta2, 'cream', [C(K(('trafficjam10', 0.5)), WLEFT, S('s85') - 0.1, ta2, 'none')] + [
        MixedText(ln('"This traffic is ', 'awful', '"'), 54, hx('111111'), (WLEFT[2] + 1920) / 2, 420, S('s85') + 0.1, ta2, wdur=0.9, fout=0.35, shadow=False),
        MixedText(ln('"At least I get to finish my ', 'podcast', '"'), 54, hx('111111'), (WLEFT[2] + 1920) / 2, 540, at('s85', 'least'), ta2, wdur=0.9, fout=0.35, shadow=False)], name='swap_traffic'))
    sc.append(Scene(ta2, tb2, 'cream', [C(K(('stretchbed27', 3.0)), WLEFT, ta2, tb2, 'none')] + [
        MixedText(ln('"This day was a ', 'disaster', '"'), 54, hx('111111'), (WLEFT[2] + 1920) / 2, 420, ta2 + 0.25, tb2, wdur=0.9, fout=0.35, shadow=False),
        MixedText(ln("\"I'm proud I got ", 'through it', '"'), 54, hx('111111'), (WLEFT[2] + 1920) / 2, 540, at('s85', 'proud'), tb2, wdur=0.9, fout=0.35, shadow=False)], name='swap_day'))
    sc.append(single(('journal4', 0.3), tb2, S('s86') - 0.1, 'three_good_moments'))
    sc.append(single(('sunkissed9', 0.2), S('s86') - 0.1, E('s87') + 0.35, 'radiant_glow', fout=0.8))
    # ---------------- 8. MASCULINE ENERGY ----------------
    sc += point_break('s87', 's88', '8. Masculine Energy', 'card8')
    sc.append(single(('officewoman6', 0.3), E('s88') + 0.75, S('s90') - 0.1, 'taken_seriously', grow=True))
    sc.append(single(('officewoman33', 2.0), S('s90') - 0.1, S('s91') - 0.1, 'sharp_words'))
    sc.append(qalone([(ln("But respect doesn't come from being ", 'harsh'), S('s91')), (ln('it comes from being ', 'calm', ' and clear'), S('s92'))], S('s91') - 0.1, S('s93') - 0.1, 'calm_and_clear', size=74))
    sc.append(rin([('workchat16', 6.8)], [], [(ln('I softened without ', 'shrinking'), S('s93')), (ln('gentle voice, ', 'firm', ' words'), S('s94'))], S('s93') - 0.1, S('s95') - 0.1, 'soften_not_shrink'))
    sc.append(wsp(('greetfriend48', 0.0, 0.8), [(ln('"That\'s not ', 'acceptable', '"'), at('s95', 'cold')), (ln('"That doesn\'t work for ', 'me', '."'), at('s95', 'doesn')), (ln("\"Here's what would work ", 'better', '."'), at('s95', 'here'))], S('s95') - 0.1, S('s97') - 0.1, 'swap_words', size=52))
    sc.append(pair([('complimentfriend24', 0.3), ('kitchendance1', 0.3)], [0, S('s98')], S('s97') - 0.1, S('s99') - 0.1, 'warm_kind'))
    sc.append(qalone([(ln('femininity and strength'), S('s99') + 0.1), (ln('can coexist ', 'beautifully'), S('s100'))], S('s99') - 0.1, E('s100') + 0.35, 'coexist'))
    # ---------------- 9. REACTING TO DRAMA ----------------
    sc += point_break('s100', 's101', '9. Reacting to Drama', 'card9')
    sc.append(qalone([(ln('those little comments'), at('s102', 'those')), (ln("that aren't quite ", 'compliments'), at('s102', 'quite'))], E('s101') + 0.75, S('s103') - 0.1, 'not_quite_compliments', size=80))
    sc.append(wsp(('mirroroutfit7', 0.0, 0.95), [(ln('"Oh, you\'re dressed up ', 'today', '."'), S('s103') + 0.1), (ln('"Must be nice to have so much ', 'free time', '."'), at('s103', 'must')), (ln('"Thank ', 'you', '."'), at('s103', 'thank'))], S('s103') - 0.1, S('s104') - 0.1, 'silent_digs', size=52))
    sc.append(rin([('ventfriend27', 0.0, 0.83)], [], [(ln('"Oh, I wouldn\'t know ', 'about that', '."'), S('s105') + 0.1)], S('s104') - 0.1, S('s106') - 0.1, 'gossip_wouldnt_know', size=60))
    sc.append(qalone([(ln("I don't need to ", 'reply', ' at all'), at('s106', 'need')), (ln('Not every comment deserves a ', 'response'), S('s107')), (ln('not every fire needs your ', 'energy'), S('s108'))], S('s106') - 0.1, S('s109') - 0.1, 'group_chat_not_every', size=70))
    sc.append(single(('calmtea39', 14.4), S('s109') - 0.1, E('s110') + 0.35, 'silence_is_peace', fout=0.8))
    # ---------------- 10. NEGLECTING MY HEALTH ----------------
    sc += point_break('s110', 's111', '10. Neglecting My Health', 'card10')
    sc.append(single(('highlighter46', 0.0), E('s111') + 0.75, S('s113') - 0.1, 'glow_from_makeup', grow=True))
    sc.append(single(('stretchbed1', 7.2, 0.9), S('s113') - 0.1, S('s114') - 0.1, 'tired_body'))
    sc.append(pair([('sleeping43', 0.0), ('walklunch4', 0.3)], [0, at('s114', 'movement')], S('s114') - 0.1, S('s115') - 0.1, 'sleep_move_water'))
    sc.append(single(('simpleskin4', 13.0), S('s115') - 0.1, S('s116') - 0.1, 'simple_routine'))
    sc.append(single(('sleepbed44', 0.3), S('s116') - 0.1, S('s117') - 0.1, 'same_time'))
    sc.append(single(('waterglass20', 9.2), S('s117') - 0.1, S('s118') - 0.1, 'glass_of_water'))
    t5b = [S('s118') - 0.1, at('s118', 'intention'), at('s118', 'pilates'), at('s118', 'strength'), at('s118', 'dancing')]
    sc.append(fiv([('walklunch48', 2.0), ('pilates23', 3.0), ('pilates30', 3.0), ('strength8', 4.8), ('kitchendancing1', 2.0)], t5b, S('s118') - 0.1, S('s119') - 0.1, 'walk_pilates_strength_dance'))
    sc.append(thirds([('leavingdoor23', 15.5), ('pilates26', 3.0), ('handsflowers15', 5.0)], [0, at('s119', 'posture'), at('s119', 'patience')], S('s119') - 0.1, S('s120') - 0.1, 'skin_posture_patience'))
    sc.append(single(('sunkissed34', 3.3), S('s120') - 0.1, E('s120') + 0.35, 'taking_care', fout=0.8))
    # ---------------- REMEMBER THIS + OUTRO ----------------
    sc += point_break('s120', 's121', 'Remember this', 'card_remember')
    sc.append(single(('journal47', 0.3), E('s121') + 0.75, S('s124') - 0.1, 'start_with_one', grow=True))
    sc.append(single(('arrivecalm12', 0.3), S('s124') - 0.1, S('s125') - 0.1, 'thats_me'))
    sc.append(qalone([(ln("elegance isn't only about what you ", 'add'), S('s125')), (ln("sometimes it's what you're ready to ", 'leave behind'), at('s126', 'about'))], S('s125') - 0.1, S('s127') - 0.1, 'leave_behind', size=70))
    sc.append(single(('textinghands40', 0.0), S('s127') - 0.1, S('s128') - 0.1, 'comments'))
    sc.append(single(('turnpage1', 2.0), S('s128') - 0.1, S('s129') - 0.1, 'part_two'))
    sc.append(single(('walklunch44', 0.3), S('s129') - 0.1, S('s131') - 0.1, 'thank_you'))
    sc.append(single(('byecafe27', 0.2, 0.76), S('s131') - 0.1, E('s133') + 0.5, 'bye'))
    sc.append(Scene(E('s133') + 0.5, DUR, 'black', [UserLogo(E('s133') + 0.5, DUR, width=470, fin=0.8, fout=0.8)], logo=False, trans='dissolve', tdur=0.8, name='outro'))
    sc = [s for s in sc if s is not None]
    dup = sorted({c for c in CLIPS if CLIPS.count(c) > 1})
    assert not dup, f'clip used twice: {dup}'
    for a, b in zip(sc, sc[1:]): assert abs(a.t1 - b.t0) < 1e-6, (a.name, a.t1, b.name, b.t0)
    return sc

if __name__ == '__main__':
    s = build(); print(len(s), 'scenes,', len(CLIPS), 'clips, all unique; ends', s[-1].t1)
