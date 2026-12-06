"""Render a one-page newspaper PNG summing up Sunday 6 December 2026.

Standard library only; all story text is baked in because the grading
sandbox has no network access.
"""

import os, struct, zlib, json, base64

FONT = json.loads(zlib.decompress(base64.b85decode('c-p;NYnLrG5&bLUU5dDvt4Zb234CBFpr|0IDCl@UfP#Pu$OYuF`0u86RVC@ynHfOWI;Z+fcRG(sJ$6-PzIyQZ?T_Dk=fTrgUp@F~qc=WZUp@5KSMmDFFYTMIuWm|hH*0q7&sw5Ua@;ngL`-wJzRH2`3ymRi%N&;0$WwIfc_D5~F^6_9`;?bQkFKvC{0!r^!JG`6b=W`)kGU)n)bA+YFP=x+wDCJC?Rlo$DTaN{maD@i9o9SIl@`}#wB#Z*@WYVx;_h^j*BZ^}j%i~V#(sXYWaD&B$zd+Bpr1(6T|K<`qsu`{?FD^e1kB+D%pvX9-!_mLRpLw?(;SVq{VeM{)@DU}59k!b{v5-`K5R50^H@QpFj0tHAfx0URMQ=6b4-iZz5d0Ch_wze(M5MH_e*dKkzCw-;Vo^KkhYih-ZCyBd#Fg1@n6LFwU1wn*TEGpeH3@gr3r4lTg%l&hQKU-$+PH_sK$fTD9h`8zwJeI`z!7CA<5#fjo+qY`})L&$L9pqaRsCOdb5=iE1_v^*=&n=)%dG=-bU|PuY!*dTS~Y|ISOOt*&;1T-^<{kNOEUosvfg==~RldyG<(ZNV^`eW?;~lc~F*08I*si6z7=O#3kNp+FwIyRvP-6qQjD7T)=^d)l!X#N1d*Y4K^)HCLU?Ynct&Klp)u_H=V(xegjUF{eCpIhAQd-zAn6tc4_@^|1pSKhm2PPxV!}3B)jBNVL#wBnk+cnj4%Xk2sLJ}oEX&T^022vF%nCdkIVYvk1nH$zGuQ9eewX9!K>%ylwDvm#of|0>UY#x8#Ap3=Csq+DGB?3d$92O|5`XClm!u+!2&4m?RU4iw~SrvUarKIo0>f!<gP6@LD&mSf!;iNJ*TGXn8WW)Llw+~?%tu_8OrVe9z5$pvl{F%-0*JERq;8jAqln@u%+-T>>`&1N@7O-wG#<o%e}x{vOeeq=H>pRsfxJKKb*4IC2=Sezxjoopj;N}mj!mR3;Z9?;G#{zFR^U9YFsYX(;_Aod)jmz9EX*`4hbDAZy*%IzHUZPhox?Mn>`0y3pFGex;9uy`yb+&Q{gtXF2ob7HF!2j%})>jY-;|1XW0x6@ULAPd?i*vqKcXGm4qX2Y!GE03@L&vL{eel7jZY0&02JVW%#kISR_vXHY_Fa*csNhp=o|K$3+43pG?$kCkBE}5prK3=b3w*xgKXu^TW%+*VIBJ{m&aoUt_rJ83AQt#0zf-hDX?YexcfEb2JeuFLSA^8$!F=dlRDtj8;{X9W+_22tWcfS)jX`TA`U8h0-e06@_bWow#t{Ov42Otmb)b&M(ob7Hkpu{VRs0z8cciz_C>z&`Ltj@NL$Hji>1HZ)YoE#_v#@8@#Zv=@Q*=?d{EGjOnxN!eiGUAUzr7m#68IPCqH4duIhpy)&)hedb@pGAue51?0?sUM4oi-zOGTWl@v>VEIPeP|lL)*#vQeW}DwVg951xPqU}RGf-Hd8h4qCP@kKUW7zk2SOH>fw4y6as)b4H(xFW3fH#S(zRx`_g6y@+a;;u9N&n0fKh}7cFARfMoB5B8?B0=A4T&J^CwLR^4ebSg3thy{7I(m_e-2(nS=gz<+$mB~hW!i9$(xw*FEv$B=8>AY0?4Zg@b<pf){zS(V6YD+G1Fj925V5cd>cXf@WkK>c&o8&?Ht^_(s5r}TDsw*6Ae7Z$F~~PGnCA$kiGc#|48M>o{L5N7~}Lk_qOL8B=N?zdy%sSf|}1rPYpdj>2COkQj0lI_&bDtnN^ga2Q<vyC&RR6HLZcCwl<Q|&283HQg=ghKi!C5?BeG&H*{C34Av~gXXYRo&CDGaSCMCuh!y}3F@BRX_C4Z?obkq3i$4EjXxaL#wn?ef1V0uexFP93H7CYQ3z3moCZLmM<||FP0ZECrP*j-x`Np%G+B6{JY?dB)Po_C<zC^W%ZhQnb4#MRxj<^wzxuGL~8_U5kQCg9OZSXg&HW=y46TxfJ(N+Q=*<iKFzMIh;<h#OQx5ntrZS1;*UxE_=+9f3lx;7z~==>JCG5g|eKw85HooW#k)2ZK|Bn>NR6IRkDtOU4fT<Fwk+^8<tdkdJM#(t@Ysn!%Dg^ME@?6tVm#=uIm-Z0PHrV{#ua-1{K@f15+XGx+Uo^cscnkAb9eE^l%L}h);JCU$-vLdmqGv%PssN`s6y|z;O%KDWmM|5HNY_LSL9c>#xMq3O5Xk1~G3Z2N`Vi*@l+~jXL8E?C{l1H)J1EfKt*jVHX5kaU)mSHgyQ%(j^&zw-WK;BwBaFG}yIo(0|$!Wj~8fMKgVm(_{&F0~4MD29f^@4<Of;|EAOwODnb?Thny;8{O@VUXgAL~7p=7gEt^ltD)!|U-f>qvsv;~Vnvx&RsJnbEk4dkizS9r#v0tKoRppbO~f=`p{GQN?Z^_O!l>*T1JuS`1eQz;QF?G<LMlc3#rqv*t7W+7ycD3rGk`Y%Yu+0Dq;{Cv3?x0?_=+54rPfeanRT@9{yihYGO0%$N}utO_h}9*FrbpEk!2BLs7yo}z#oH<ZaE_``Ly7t=V}TXU8-t4chnT=gB{bLc|CDBe6aVCfzX!P=8XRub#|Xf@2D!yrw=>$Vrdyi?nlNbhqSo0yjj4~F>uq=G?JkW;+2Q<9y6cC&%^rADKcN(&t<B9SRO;1Q>bJCHXu<z`=u{)0{Fs!sWRv0R}bBKHb6mOua-OF)gG-4BF_Jqp&L1-VzhFqjAdJ}Iz&%BY+*z=cf#n5DQl@f}Z`lo^Vb{gC=bv#fDjw9{&AAmZd;_Pz>;EtrK*;?F2Za*l%T_yX&jQ$$uUH#3EK{A5@S6|3Ck-_+C0gBf<D+P21hHt^{ADZ{9uE?&3#291u0WZQ(EG<x*tYYr*i{NV9a;inZSgIdmj8C!rDnoR^xKWNh3yt5?6#es=4YwU4TEq|CEZzBk3aT1YBT#DGd!?NuodEVu=`}OB6INgi@!A|^V;gC!H`h+76DB7SoUbOi4`2(L9B%&Kd=p@Br6t^|Y8tRtHeQA^Pz&M&Hdch#~WT<%{Ddu?zYG-o#VD)sWvpeg%&TJAR&;tR92F@O=$W%?=^G9lPjs#G#J|<Jg34=-jJ$0H`EnE9)?;7-YaWjnV^s>mAjvbLmMd)dxMn*9_S?8t+0Y7i~jH-9)Irk(5kh^t&Pd1A`m9=TdQ!a0r_Ia?AYkxeL)HCM9FrMPfOtb2e8W+ifysC!2bSxK_HvIxwx!jkn{^8f=B_uXcjn)Yo@|}R+h#o^?Xcz**6+%mo%IGXAjZQV^y$ygWgCH0MDO`IK;;WLSCL<jPE!y`h2X({Hs||W!1RhL^fNc8CskD*y8ps&Zef3QFovCt=K*V)YOvhb3wg8PxRpF!J=XbXV12<E}_ZGWfvzmM%7Ookco(~VO%+=gIvjAzq6CfBI{QyC(15cR^;-Af(ObN2rtlx*5?Vba+eCO{}n%zt1k%PEI)m$OBHR>K^D!%SLxop@RVQQSIMnLo8>fS-%?WbIn8u`}`02hx?D>`oy-~}@_bL;d9Aet7WB2o2C6oF_P_`~rLJxv3^*w5CKAhCxcy*D;Xn=B#e9tI?xdL76Mk|T>&uqp_*oF}Pr*dR>BQs28@?~Z^{q#6Lwe4e`xhu^6rx}UWk9{`==eUzTF8d0b&u{J?;B|+UQZf{PazlgzhR;v(y9VF`oRIlJ5tIfclq^AF^sV7ZNN=6)tye3G>L*!y6?Tk`Yf<N&9P1dzdXHzXYRf#QmO_WaD2p({gOjAj-PgN72EAQ&r&BOmh%`@ysRPThwQ~9zp6LUo#STbEjbq!*mNCp%e0~4bhrBS++U^(;@!;Pfe2L2yWuiZKRPL;~lcB9XGu2vyUml5s#-DAE=5Vax6&b?5O3=VhbPsyl3ChI<!fI&Vb0YVo(qv)u>DhRMD_vizk9*j*jMt3K<rv;b{hLcGm^(A_c3dsYpWynj6YU0VNZ~u(Sp)Xx9dlrdYmh-cC7=d3ndSz&XZNEgPI^o`ce3SkC@E-cJA$uqG(Lra>@_X8z{U)wTfZvTS&Dj6rk?>pk)NcZgz>jeMg12})>T<^>z4kcFYY_nsC2iFClT|iiF;|xL3{Y01DkSf}IP!(G>QvI(Ny-s}1`+wFbz^BioBZrDm6PV^-p#&N{JG?-%J8~V{Vw&+tR$ENPAeL9k}+bn^@GZ((n5nKMQWdK=4jF^hv@+uFqJv|=k@rQHZUdo;$XS)bh%_J^?AlHtGv+a)Z3Sb0z+L&^MDqpLy;iTRe0u3FtjYs6^$?iNFOM$Xfg72wQN+`ulufZ*K+jB-|GH0)1~7s2ja&rg>LVUkQLH8R=Nvka~wb_S!ABIq`q{;uYTkE;|Y)?Ex;j5q~R6|gE<XNdW}?tr3_Wp)7iTB`5F0tntAGHlg+1lZ@tE3K_rejO05sr2V1WD?z%aaBfnGWYd2$K{!|<2+0nQ!d#R+Cvq-Od7)YN2_0pL@^MlFZcsHc9-rD!Zd(B;p953L39YY&ct9($k%DrkOf_l?^$o1~=0JvmTlxIexBEZ7;MsEGty!o`gNmd=HmtGuosKx3~w`Ig=_x`i%%u?Cw7w=DAY3nQi&VG(M)1046TSztPOnS6UBn@0<%iuQ!CJkn>|5`C>zRRIditDDpRD1Jk^`$tH#7_<kpeQxV1V^A}->DQ()=wlgF;$Xw9hSLawgraC@a1{PGF6OLD1Vu8LEjPbI7;Qz=gQ#$tuOI6a#GF=$qXH)($Lb?$!e(lFCXkJi8K`;4n_`SQbcK%vK*Xr+)|3wIf&br{}#dQkb@%42S0I=nbU*uaw<a3a8q38_yh1_4p9y&V3j!kMbr=aHwfcKi6_sXYLqzR;jWt7HAxP%Dxp1P=*7#vT4m=bhjcmb^ytyoU;h^eJk)*')))
W = H = 1024
px = bytearray(W * H * 3)

def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0,y0), min(H,y1)):
        base = y * W * 3
        for x in range(max(0,x0), min(W,x1)):
            i = base + x * 3
            px[i:i+3] = bytes(c)

def circle(cx, cy, r, c):
    for y in range(cy-r, cy+r+1):
        for x in range(cx-r, cx+r+1):
            if (x-cx)*(x-cx) + (y-cy)*(y-cy) <= r*r:
                set_px(x, y, c)

def text_width(s, font, scale):
    f = FONT[font]
    return sum(f.get(ch, f[' '])[0] for ch in s) * scale

def draw_text(x, y, s, font, scale, c):
    f = FONT[font]
    cx = x
    for ch in s:
        g = f.get(ch, f[' '])
        adv = g[0]
        if len(g) > 4:
            _, ox, oy, w, h, rows = g
            for ry in range(h):
                bits = rows[ry]
                for rx in range(w):
                    if bits & (1 << (w - 1 - rx)):
                        for sy in range(scale):
                            for sx in range(scale):
                                set_px(cx + (ox+rx)*scale + sx, y + (oy+ry)*scale + sy, c)
        cx += adv * scale
    return cx - x

def wrap(s, font, scale, maxw):
    words = s.split()
    lines, cur = [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if text_width(t, font, scale) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def draw_wrapped(x, y, s, font, scale, c, maxw, leading):
    for ln in wrap(s, font, scale, maxw):
        draw_text(x, y, ln, font, scale, c)
        y += leading
    return y

INK = (26,26,26); RED = (176,42,42); NAVY = (31,58,95); GRAY = (90,90,90)
rect(0,0,W,H,(247,243,234))
# Masthead
title = "THE SUNDAY WORLD"
tw = text_width(title, 'serif', 3)
draw_text((W-tw)//2, 18, title, 'serif', 3, INK)
rect(40, 92, W-40, 95, INK); rect(40, 99, W-40, 101, INK)
date_line = "Sunday, 6 December 2026 (UTC) - World news in one page"
draw_text((W-text_width(date_line,'sans',1))//2, 108, date_line, 'sans', 1, GRAY)
rect(40, 140, W-40, 141, GRAY)

# Lead story
draw_text(40, 150, "LEAD STORY - GAZA", 'sans', 1, RED)
y = draw_wrapped(40, 172, "Israel says it killed Hamas military chief in Gaza", 'serif', 2, INK, 600, 48)
lead_body = "Israel announced on Sunday that its forces killed the head of Hamas's military wing in Gaza, as tensions also rose in Lebanon and Yemen."
y = draw_wrapped(40, y+6, lead_body, 'sans', 1, INK, 600, 24)
draw_text(40, y+4, "Source: Sumi News bulletin - 6 December 2026", 'sans', 1, NAVY)
# Lead illustration: skyline at dusk
rect(660, 172, 984, 420, (44,62,96))
circle(905, 225, 34, (240,190,90))
for bx, bw, bh in [(675,46,120),(730,60,170),(800,40,95),(850,66,150),(925,44,110)]:
    rect(bx, 420-bh, bx+bw, 420, (18,24,38))
for wy in range(300, 410, 18):
    for wx in range(685, 970, 26):
        if (wx*7+wy) % 3 == 0: rect(wx, wy, wx+7, wy+9, (250,220,140))
rect(660, 420, 984, 424, INK)
draw_wrapped(660, 432, "Gaza skyline at dusk (illustration).", 'sans', 1, GRAY, 324, 22)
rect(40, 478, W-40, 479, GRAY)

cards = [
    ("US executes Fort Hood shooter by firing squad",
     "The US military executed former Army Maj. Nidal Hasan at Fort Hood, Texas - the first US military firing-squad execution since 1961.",
     "Source: Anadolu Agency briefing - 6 December 2026"),
    ("Militants attack Reko Diq mine in Pakistan",
     "Separatist militants attacked the Reko Diq copper and gold project in Balochistan; eight hostages were killed, reports said.",
     "Source: Horizon world briefing - 6 December 2026"),
    ("Russian strikes kill five in southeastern Ukraine",
     "Russian strikes killed five people and injured 40 in southeastern Ukraine, as attacks on cities and infrastructure continued.",
     "Source: Sumi News bulletin - 6 December 2026"),
    ("Eisenkot faces midnight deadline in Israel",
     "Opposition leader Gadi Eisenkot must tell President Isaac Herzog by midnight Sunday that he has formed a government, or seek a 14-day extension.",
     "Source: While You Were Out briefing - 6 December 2026"),
]
positions = [(40, 492), (522, 492), (40, 712), (522, 712)]
for (head, body, src), (cx, cy) in zip(cards, positions):
    rect(cx, cy, cx+462, cy+3, RED)
    yy = draw_wrapped(cx, cy+12, head, 'serif', 1, INK, 462, 26)
    yy = draw_wrapped(cx, yy+4, body, 'sans', 1, INK, 462, 23)
    draw_wrapped(cx, yy+4, src, 'sans', 1, NAVY, 462, 22)

rect(40, 932, W-40, 933, GRAY)
draw_wrapped(40, 942, "In brief: Gambia - voting closes as President Barrow seeks a third term (Sumi News, 6 December 2026). Australia - under-16 social-media ban affects 1.5 million accounts (Horizon, 6 December 2026).", 'sans', 1, INK, 944, 23)
rect(40, 1004, W-40, 1005, INK)

def chunk(kind, data):
    return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data) & 0xffffffff)

raw = b''.join(b'\x00' + bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
png = (b'\x89PNG\r\n\x1a\n'
       + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
       + chunk(b'IDAT', zlib.compress(raw, 9))
       + chunk(b'IEND', b''))
out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, 'entry.png'), 'wb') as fh:
    fh.write(png)
