# ================= další střihy =================
N2={}; H2={}
def rk(g,mat,t,r,th=.008):
    def f():
        for s in 'lr':
            p,d=g.arm(s,t); a=d.orthogonal().normalized(); b=d.cross(a); tube([g.h.pt(('upperarm_' if t<1 else 'lowerarm_')+s,p+(a*math.cos(q)+b*math.sin(q))*r) for q in[2*math.pi*k/14 for k in range(14)]],th,mat,cyclic=True)
    tag(f,'sleeve')
def rng(g,z,off,n=48):
    L=[]
    for j in range(n):
        a=2*math.pi*j/n; d=Vector((math.cos(a),math.sin(a),0)); q=g.bvh_t.ray_cast(Vector((0,.0,z)),d)[0] or d*.12; L.append(q+d*off)
    # vyhladit
    for _ in range(3): L=[(L[i-1]+L[i]*2+L[(i+1)%n])/4 for i in range(n)]
    return L
def PT(p): return (Ps if p.z>.2 else Pp)(p)
def ob(g,mat,z,th=.007,off=.012): tag(lambda:tube([PT(p) for p in rng(g,z,off)],th,mat,cyclic=True),'spine' if z>.2 else 'pelvis')
def vol(g,mat,z0,z1,o0,o1,waves=16,amp=.10,rows=5,thick=.004,n=144):
    """volán kolem trupu"""
    A_=rng(g,z0,0,n); R=[]
    for i in range(rows+1):
        t=i/rows; L=[]
        for j,p in enumerate(A_): d=Vector((p.x,p.y,0)); l=d.length; a=2*math.pi*j/n; k=o0+(o1-o0)*t+amp*l*t*math.sin(a*waves); q=d/l*(l+k); L.append(PT(Vector((q.x,q.y,z0+(z1-z0)*t))))
        R.append(L)
    tag(lambda:loft(R,mat,True,thick),'spine' if z0>.2 else 'pelvis')
def zv(g,mat,prof,waves=0,amp=0,bone='skirt',n=132,rows=16,vl=0,thick=.004,hide=True,off=.012,gap=0):
    """sukně podle profilu [(z, rozšíření)], vl = vlečka"""
    h_=g.h; w=ell(h_,.125); zs=[p[0] for p in prof]; rs=[p[1] for p in prof]; R=[]; N_=n+1 if gap else n
    if prof[0][0]==.125 and k_ne(mat): g._sk=g._sk or mat
    for i in range(rows+1):
        u=i/rows*(len(prof)-1); k=min(int(u),len(prof)-2); f=u-k; c=(3*f*f-2*f**3); z=zs[k]+(zs[k+1]-zs[k])*f; r=rs[k]+(rs[k+1]-rs[k])*(f*.5+c*.5); t=i/rows; b=ell(h_,max(z,0.)); L=[]
        for j in range(N_):
            a=(-math.pi/2+gap+(2*math.pi-2*gap)*j/n) if gap else 2*math.pi*j/n; q=1+amp*t**.7*math.sin(a*waves); rx=(max(b[0],w[0]+r)+off)*q; ry=(max(b[1],w[1]+r)+off*1.2)*q; y=b[2]*min(1,t*2)+w[2]*(1-min(1,t*2))+ry*math.sin(a)+vl*t**3*max(0,math.sin(a))**1.4
            L.append(Pp((rx*math.cos(a),y,z)))
        R.append(L)
    tag(lambda:loft(R,mat,not gap,thick),bone); lo=min(zs)
    if hide and not gap: g.hide.append(lambda c:max(lo+.05,-.36)<c.z<zs[0]-.015 and abs(c.x)<.21)
def knot(g,x,z,s,mat,off=.03): p=surf(g,x,z,off)[0]; tag(lambda:(squish(p,(s*.5,s*.45,s*.5),mat,.8),[squish(p+Vector((sg*s*.42,-.004,-s*.34)),(s*.30,s*.16,s*.75),mat,.6,(0,-sg*.55,0)) for sg in(1,-1)]),'spine' if z>.2 else 'pelvis')
def pruhy_n(g,mat,strany=(1,-1),hem=-.70): # lampas na kalhotách
    def f():
        for sg,s in((1,'l'),(-1,'r')):
            pts=[]
            for z in(.08,.0,-.10,-.20,-.30,-.40,-.50,-.60,hem):
                q=g.bvh_t.ray_cast(Vector((sg*1,.0,z)),Vector((-sg,0,0)))[0]
                if q is None: continue
                if z>-.05 and abs(q.x)>.2: q=Vector((sg*ell(g.h,max(z,0))[0],0,z))
                pts.append(g.h.pt('pelvis' if z>-.05 else ('thigh_' if z>g.h.h['calf_l'][2] else 'calf_')+s,q+Vector((sg*(.020+.030*max(0,-z)),0,0))))
            tube(pts,.010,mat,flat=.5)
    tag(f,'skirt')
def boky(g,mat): # náprsenka pro vesty
    pass
LE=lambda:M(m,rough=.30); VE=lambda:M(m,'velvet'); SE=lambda:M(m,'sequin'); DE=lambda:M(m,'denim'); FU=lambda:M(m,'fur'); TU=lambda c=m:M(c,'tulle'); F2=lambda:M(m2,F); K2=lambda:M(m2,'knit')
# --- trička
N2['tee_long']=lambda g:T(g,FA(),1.88,.02,'crew',.011,5,loose=.05)
N2['tee_v']=lambda g:T(g,FA(),.5,.03,'v',.011,5,loose=.06)
N2['tee_ringer']=lambda g:(T(g,FA(),.5,.04,'crew',.012,5,loose=.05),neckring(g,.054,.008,.009,F2()),rk(g,F2(),.49,.063,.008))
N2['tee_pocket']=lambda g:(T(g,FA(),.6,.0,'crew',.014,6,loose=.14),pocket(g,.062,.34,.055,.062,F2(),.026))
def teepr(g):
    T(g,FA(),.62,.0,'crew',.014,6,loose=.14); p,n=surf(g,0,.33,.028); tag(lambda:(squish(p,(.15,.008,.12),M(m2),.3),squish(p+Vector((.022,-.003,.018)),(.052,.008,.052),M(m3),1),squish(p+Vector((-.018,-.004,-.026)),(.10,.008,.045),M(m),.7)),'spine')
N2['tee_print']=teepr
N2['tee_rainbow']=lambda g:(T(g,FA(),.55,.03,'crew',.012,5,loose=.06),[tag(lambda r=r,c=c:tube([surf(g,r*math.cos(a),.315+r*math.sin(a),.022)[0] for a in np.linspace(.1,math.pi-.1,9)],.0062,M(c)),'spine') for r,c in((.062,'#f07f96'),(.050,'#ffd27a'),(.038,'#8fd0c4'),(.026,'#9cb8ee'))])
N2['tee_knot']=lambda g:(T(g,FA(),.5,.13,'crew',.013,5,loose=.05),knot(g,0,.155,.060,FA()))
N2['tee_off']=lambda g:(strapless(g,FA(),.02,.012,.385),sleeves(g,FA(),[(.12,.060),(.5,.066),(.8,.070)]),vol(g,FA(),.385,.36,.010,.014,0,0,2),strapsS(g,FA(),.005))
N2['raglan']=lambda g:(T(g,FA(),.24,.02,'crew',.012,5,loose=.08),sleeves(g,F2(),[(-.02,.060),(.4,.062),(1.0,.056),(1.35,.050)]),neckring(g,.054,.008,.009,F2()))
N2['polo']=lambda g:(T(g,FA(),.52,.02,'crew',.012,5,loose=.06),tag(lambda:g.collar(F2())),tag(lambda:g.buttons(F2(),[.41,.37],.018)),rk(g,F2(),.51,.062,.006))
N2['polo_knit']=lambda g:(T(g,KN(),.7,.05,'crew',.013,5,loose=.03),tag(lambda:g.collar(KN())),tag(lambda:g.buttons(M(m2),[.41,.37],.020)))
# --- tílka a topy
N2['tank_rib']=lambda g:(T(g,KN(),None,.02,'square',.009,3),)
N2['tank_loose']=lambda g:(T(g,FA(),None,.0,'crew',.014,5,loose=.18),neckring(g,.056,.004,.008,F2()))
N2['tank_print']=lambda g:(T(g,FA(),None,.02,'crew',.012,4,loose=.08),logo(g,M(m2),.33,.09,.022,2))
N2['tube_top']=lambda g:(strapless(g,KN(),.17,.010,.385),ob(g,KN(),.375,.009,.012))
N2['bustier']=lambda g:(strapless(g,SAT(),.17,.010,.39),strapsS(g,SAT(),.009),tag(lambda:g.buttons(M(m2),[.35,.30,.25,.20],.018)))
N2['smock_top']=lambda g:(strapless(g,FA(),.10,.010,.385),[ob(g,FA(),z,.0055,.013) for z in(.375,.35,.325,.30,.275)],vol(g,FA(),.13,.04,.012,.045,14,.07),strapsS(g,FA(),.007))
N2['babydoll']=lambda g:(strapless(g,FA(),.24,.010,.385),strapsS(g,M(m2,'satin'),.006),vol(g,FA(),.265,.03,.010,.085,12,.06,8),ob(g,M(m2,'satin'),.265,.007,.016),ribbon(g,surf(g,0,.265,.03)[0],.034,M(m2,'satin')))
N2['one_shoulder']=lambda g:(strapless(g,SAT(),.05,.010,.385),tag(lambda:tube([surf(g,.085,.36,.014)[0],surf(g,.082,.42,.014)[0],Ps((.088,-.02,.545)),Ps((.088,.05,.535)),Ps((.08,.10,.44)),Ps((.075,.11,.36))],.022,SAT(),flat=.45),'spine'))
N2['sequin_top']=lambda g:(strapless(g,SE(),.04,.010,.382),strapsS(g,SE(),.006))
N2['fringe_top']=lambda g:(T(g,FA(),None,.12,'square',.010,3),[tag(lambda z=z,q=q:[tube([PT(p),PT(p+Vector((p.x*.06,p.y*.06,-.030))),PT(p+Vector((p.x*.08,p.y*.08,-.060))),PT(p+Vector((p.x*.06,p.y*.06,-.085)))],.0035,F2(),res=3) for p in rng(g,z,.018,40)],'spine') for q,z in enumerate((.30,.22))])
N2['feather_top']=lambda g:(strapless(g,SAT(),.05,.010,.38),vol(g,FU(),.392,.335,.012,.040,26,.10,4,.008))
N2['halter_neck']=lambda g:(T(g,FA(),None,.05,'turtle',.010,4),)
N2['cami_lace']=lambda g:(strapless(g,SAT(),.03,.009,.38),strapsS(g,M(m2,'satin'),.004),vol(g,F2(),.385,.350,.010,.016,30,.03,2,.003))
N2['wrap_ballet']=lambda g:(T(g,KN(),1.9,.13,'v',.012,4,loose=.02),tag(lambda:g.belt(KN(),z=.145,r=.012),'pelvis'),knot(g,.07,.145,.05,KN(),.032))
# --- halenky a košile
def camp(g): T(g,FA(),.62,.0,'v',.015,6,loose=.20); tag(lambda:g.collar(FA())); tag(lambda:g.buttons(M(m2),[.33,.25,.17,.09],.030))
N2['shirt_short']=camp
def bigsh(g): T(g,FA(),1.8,-.09,'crew',.017,7,loose=.34); tag(lambda:g.collar(FA())); tag(lambda:g.buttons(M(m2),[.41,.32,.23,.14,.05],.032)); pocket(g,.062,.34,.055,.06,FA(),.034); cuffs(g,FA(),1.78,.042,.008)
N2['shirt_big']=bigsh
N2['shirt_tied']=lambda g:(T(g,FA(),1.3,.13,'v',.012,5,loose=.05),tag(lambda:g.collar(FA())),tag(lambda:g.buttons(M(m2),[.34,.28,.22],.020)),knot(g,0,.155,.066,FA()))
N2['shirt_dot']=lambda g:(shirt(g),tag(lambda:g.collar(F2())),cuffs(g,F2(),1.82,.038,.010))
N2['blouse_bell']=lambda g:(T(g,FA(),.24,.04,'v',.010,4,loose=.06),sleeves(g,FA(),BELL))
N2['blouse_bishop']=lambda g:(T(g,SAT(),.24,.05,'v',.010,4,loose=.04),sleeves(g,SAT(),BISH),cuffs(g,SAT(),1.90,.036,.009),tag(lambda:g.buttons(M(m2),[.32,.25,.18],.018)))
def vict(g): T(g,FA(),.24,.05,'crew',.010,4); sleeves(g,FA(),PUFFL); neckring(g,.050,.026,.014,FA()); neckring(g,.054,.044,.007,FA()); [tag(lambda i=i:squish(surf(g,0,.45-i*.04,.024)[0],(.060+.010*i,.024,.030),FA(),.9),'spine') for i in range(4)]; ribbon(g,surf(g,0,.48,.044)[0],.030,M(m2,'satin'),tails=False)
N2['blouse_vict']=vict
N2['blouse_tulle']=lambda g:(T(g,SAT(),None,.05,'square',.010,3),sleeves(g,TU(),[(.02,.060),(.3,.098),(1.0,.098),(1.7,.086),(1.9,.040)],hide=False),cuffs(g,SAT(),1.90,.036,.008))
N2['blouse_peter']=lambda g:(T(g,FA(),.24,.05,'crew',.010,4),sleeves(g,FA(),PUFF),tag(lambda:g.collar(F2())),tag(lambda:g.buttons(F2(),[.40,.33,.26,.19],.018)))
N2['blouse_flutter']=lambda g:(T(g,FA(),.24,.05,'v',.010,4),sleeves(g,FA(),[(.0,.062),(.25,.100),(.62,.140)],7,.10),sleeves(g,FA(),[(.0,.060),(.15,.095),(.34,.130)],8,.10,hide=False))
N2['blouse_wrapruf']=lambda g:(T(g,FA(),.9,.10,'v',.010,4),tag(lambda:[squish(surf(g,.055-.022*i,.42-.052*i,.022)[0],(.05,.022,.060),FA(),.9,(0,.5,0)) for i in range(6)],'spine'),sk2(g,FA(),.125,.03,.0,.065,12,.07,rows=4,hide=False),knot(g,.075,.13,.05,FA(),.03))
N2['tunic']=lambda g:(T(g,FA(),.24,.02,'v',.012,5,loose=.18),sk2(g,FA(),.12,-.13,.0,.095,8,.05,1,120,8,hide=False,off=.018),sleeves(g,FA(),BELL),tag(lambda:tube([surf(g,x,z,.024)[0] for x,z in((-.045,.50),(-.03,.44),(0,.375),(.03,.44),(.045,.50))],.007,F2()),'spine'))
# --- svetry a mikiny
N2['sweater_crop']=lambda g:(T(g,KN(),1.9,.15,'crew',.017,6,loose=.08),neckring(g,.057,.004,.011,KN()))
N2['sweater_v']=lambda g:(T(g,KN(),1.9,.0,'v',.016,6,loose=.12),tag(lambda:[tube([surf(g,sg*x,z,.024)[0] for x,z in((.066,.505),(.045,.455),(.022,.405),(.002,.358))],.008,K2()) for sg in(1,-1)],'spine'),cuffs(g,K2(),1.86,.037,.010))
N2['sweater_cable']=lambda g:(T(g,KN(),1.9,-.01,'crew',.017,6,loose=.16),neckring(g,.057,.004,.013,KN()),tag(lambda:[tube([surf(g,x0+.011*math.sin(i*1.05+ph),45*.01-.028*i,.037)[0] for i in range(15)],.0078,KN()) for x0 in(-.055,0,.055) for ph in(0,math.pi)],'spine'))
N2['sweater_cowl']=lambda g:(T(g,KN(),1.9,-.02,'crew',.018,6,loose=.18),neckring(g,.064,.006,.022,KN(),-.015),neckring(g,.074,-.016,.022,KN(),-.03))
N2['sweater_off']=lambda g:(strapless(g,KN(),.0,.016,.39),sleeves(g,KN(),[(.10,.064),(.6,.064),(1.2,.060),(1.75,.056),(1.9,.040)]),ob(g,KN(),.388,.012,.016))
N2['sweater_color']=lambda g:(T(g,KN(),.24,.0,'crew',.018,6,loose=.18),sleeves(g,K2(),[(-.02,.066),(.5,.068),(1.2,.064),(1.8,.056),(1.92,.040)]),neckring(g,.058,.004,.013,K2()),vol(g,M(m3,'knit'),.06,.0,.030,.034,0,0,2,.004))
N2['turtle_big']=lambda g:(T(g,KN(),1.9,-.05,'turtle',.022,8,loose=.28),neckring(g,.062,.030,.018,KN()),neckring(g,.064,.010,.018,KN()))
N2['turtle_less']=lambda g:(T(g,KN(),None,.02,'turtle',.013,4,loose=.05),neckring(g,.054,.036,.012,KN()))
N2['vest_knit']=lambda g:(T(g,KN(),None,.02,'v',.016,5,loose=.10),tag(lambda:[tube([surf(g,sg*x,z,.024)[0] for x,z in((.066,.505),(.045,.455),(.022,.405),(.002,.358))],.008,K2()) for sg in(1,-1)],'spine'))
N2['vest_suit']=lambda g:(T(g,FA(),None,.06,'v',.013,3,loose=.02),tag(lambda:g.buttons(M(m2,metal=1,rough=.3),[.31,.25,.19,.13],.022)),[pocket(g,sg*.065,.16,.05,.010,FA(),.024) for sg in(1,-1)])
N2['hoodie_crop']=lambda g:(T(g,M(m,'knit'),1.9,.14,'crew',.019,7,loose=.12),neckring(g,.066,-.006,.021,M(m,'knit'),-.02),tag(lambda:[tube([surf(g,sg*.03,.455,.028)[0],surf(g,sg*.032,.42,.030)[0],surf(g,sg*.034,.38,.030)[0],surf(g,sg*.034,.34,.030)[0]],.0035,M(m2)) for sg in(1,-1)],'spine'),tag(lambda:squish(g.h.pt('neck_01',Vector(g.h.h['neck_01'])+Vector((0,.085,-.035))),(.20,.075,.12),M(m,'knit'),.8),'spine'))
N2['halfzip']=lambda g:(T(g,M(m,'knit'),1.9,.0,'turtle',.018,6,loose=.16),tag(lambda:tube([surf(g,0,z,.030)[0] for z in(.50,.46,.42,.38,.34)],.004,M(m2,metal=1,rough=.3)),'spine'),pocket(g,.06,.34,.05,.04,M(m2),.030))
N2['jersey']=lambda g:(T(g,FA(),.85,-.05,'v',.018,7,loose=.30),tag(lambda:[box(surf(g,x,.32,.040)[0],(.018,.006,.085),F2(),.003) for x in(-.030,.014,.052)]+[box(surf(g,.033,z,.041)[0],(.038,.006,.016),F2(),.003) for z in(.283,.357)],'spine'))
N2['sport_long']=lambda g:(T(g,FA(),1.9,.03,'turtle',.008,3),tag(lambda:tube([surf(g,0,z,.014)[0] for z in(.52,.48,.44,.40)],.0035,M(m2,metal=1,rough=.3)),'spine'),ob(g,F2(),.30,.006,.012))
N2['velvet_top']=lambda g:(T(g,VE(),1.88,.06,'v',.010,4),)
# --- přes ramena
def ponc(g):
    R=[]
    for i,(z,r) in enumerate(((.545,.070),(.525,.120),(.485,.190),(.40,.250),(.26,.290),(.11,.305),(-.02,.310))): R.append([Ps((r*math.cos(a)*1.02,-.01+r*.72*math.sin(a),z-.05*(i/6)*(1 if abs(math.cos(a))<.4 else 0))) for a in[2*math.pi*j/72 for j in range(72)]])
    tag(lambda:loft(R,KN(),True,.006),'spine'); neckring(g,.066,.006,.018,K2(),-.01)
    tag(lambda:[tube([p,p+Vector((0,0,-.02)),p+Vector((0,0,-.045)),p+Vector((0,0,-.06))],.005,K2(),res=3) for p in R[-1][::2]],'spine')
N2['poncho']=ponc
def cape(g,mt=None,trim=True):
    x=mt or VE(); R=[]
    for z,r in((.545,.075),(.525,.130),(.48,.200),(.36,.255),(.10,.285),(-.12,.31),(-.32,.335)): R.append([Ps((r*math.cos(a),r*.78*math.sin(a)+.01,z)) for a in[-math.pi/2+.42+(2*math.pi-.84)*j/80 for j in range(81)]])
    tag(lambda:loft(R,x,False,.006),'spine')
    if trim: neckring(g,.080,-.006,.026,M(m2,'fur'),-.02); ribbon(g,surf(g,0,.455,.05)[0],.040,M(m2,'satin'))
N2['cape']=cape
N2['kimono']=lambda g:(T(g,FA(),.24,.05,'crew',.022,6,open_=.055,thick=.005,loose=.14),sk2(g,FA(),.13,-.34,.015,.12,0,0,gap=.42,off=.026,hide=False,thick=.005),sleeves(g,FA(),[(.0,.070),(.5,.095),(1.0,.120),(1.35,.135)],hide=False),tag(lambda:[tube([surf(g,sg*x,z,.034)[0] for x,z in((.060,.50),(.062,.40),(.062,.30),(.062,.20),(.062,.14))],.010,F2(),flat=.5) for sg in(1,-1)],'spine'))
def vesta(g,mt,off,hem,loose,neck=True): T(g,mt,None,hem,'crew',off,6,open_=.045,thick=.008,loose=loose); neck and neckring(g,.076,-.004,.024,mt,-.01)
N2['vest_puffer']=lambda g:vesta(g,M(m,'puffer'),.032,.02,.22)
N2['vest_fur']=lambda g:vesta(g,FU(),.034,.0,.18)
N2['vest_denim']=lambda g:(vesta(g,DE(),.022,.08,.08,False),tag(lambda:g.collar(DE())),[pocket(g,sg*.085,.34,.05,.05,DE(),.028) for sg in(1,-1)])
N2['hoodie_zip']=lambda g:(T(g,M(m,'knit'),1.88,.0,'crew',.022,6,open_=.035,thick=.007,loose=.18),neckring(g,.068,-.006,.021,M(m,'knit'),-.02),cuffs(g,M(m,'knit'),1.86,.038,.010),tag(lambda:squish(g.h.pt('neck_01',Vector(g.h.h['neck_01'])+Vector((0,.090,-.035))),(.21,.080,.13),M(m,'knit'),.8),'spine'),tag(lambda:[tube([surf(g,sg*.045,z,.034)[0] for z in(.44,.40,.36,.32)],.0035,M(m2)) for sg in(1,-1)],'spine'))
N2['cardigan_crop']=lambda g:(T(g,KN(),1.85,.13,'crew',.020,5,open_=.030,thick=.007,loose=.05),tag(lambda:[squish(surf(g,.040,z,.034)[0],(.016,.008,.016),M(m2),1) for z in(.40,.33,.26,.19)],'spine'),neckring(g,.060,.0,.009,K2()))
def cardl(g): T(g,KN(),1.85,.08,'crew',.022,6,open_=.055,thick=.006,loose=.14); sk2(g,KN(),.13,-.36,.012,.075,0,0,gap=.46,off=.026,hide=False,thick=.006); [pocket(g,sg*.105,.02,.07,.075,KN(),.046) for sg in(1,-1)]; cuffs(g,KN(),1.84,.040,.010)
N2['cardigan_long']=cardl
N2['blazer_crop']=lambda g:(T(g,FA(),1.78,.12,'crew',.020,5,open_=.045,thick=.006,loose=.05),tag(lambda:g.lapels(F2())),tag(lambda:[squish(surf(g,sg*.062,z,.034)[0],(.016,.008,.016),GOLD(),1) for z in(.22,.16) for sg in(1,-1)],'spine'))
def blzl(g): T(g,FA(),1.8,-.08,'crew',.022,7,open_=.035,thick=.006,loose=.26); tag(lambda:g.lapels(FA())); tag(lambda:[squish(surf(g,sg*.055,z,.042)[0],(.018,.008,.018),GOLD(),1) for z in(.20,.13) for sg in(1,-1)],'spine'); [pocket(g,sg*.095,.05,.065,.014,FA(),.048) for sg in(1,-1)]
N2['blazer_long']=blzl
def parka(g): 
    x=FA(); T(g,x,1.86,.06,'crew',.030,7,open_=.03,thick=.009,loose=.22); sk2(g,x,.125,-.20,.020,.095,0,0,gap=.22,off=.034,hide=False,thick=.008); c=Vector(g.h.h['neck_01']); tag(lambda:squish(g.h.pt('neck_01',c+Vector((0,.095,-.03))),(.24,.10,.16),x,.8),'spine'); neckring(g,.092,-.004,.034,M(m2,'fur'),-.02); tag(lambda:g.belt(x,z=.13,r=.010),'pelvis'); [pocket(g,sg*.10,.0,.07,.075,x,.058) for sg in(1,-1)]
N2['parka']=parka
def duffle(g):
    x=KN(); T(g,x,1.85,.06,'crew',.026,6,open_=.022,thick=.008,loose=.20); sk2(g,x,.125,-.24,.016,.10,0,0,gap=.16,off=.030,hide=False,thick=.007); c=Vector(g.h.h['neck_01']); tag(lambda:squish(g.h.pt('neck_01',c+Vector((0,.092,-.035))),(.22,.09,.15),x,.8),'spine'); neckring(g,.072,-.006,.022,x,-.02)
    tag(lambda:[(tube([surf(g,-.055,z,.046)[0],surf(g,-.02,z,.048)[0],surf(g,.02,z,.048)[0],surf(g,.055,z,.046)[0]],.0045,M('#8a5a3c')),squish(surf(g,.012,z,.054)[0],(.050,.013,.013),M('#c99a66',rough=.4),1)) for z in(.40,.30,.20)],'spine')
N2['duffle']=duffle
def rain(g): x=M(m,rough=.10); T(g,x,1.85,.06,'crew',.026,6,open_=.020,thick=.006,loose=.20); sk2(g,x,.125,-.24,.014,.13,0,0,gap=.14,off=.030,hide=False,thick=.005); c=Vector(g.h.h['neck_01']); tag(lambda:squish(g.h.pt('neck_01',c+Vector((0,.090,-.03))),(.22,.09,.15),x,.8),'spine'); neckring(g,.070,-.006,.018,x,-.02); tag(lambda:[squish(surf(g,.034,z,.046)[0],(.016,.008,.016),M(m2,metal=1,rough=.3),1) for z in(.42,.34,.26,.18)],'spine')
N2['raincoat']=rain
N2['bomber']=lambda g:(T(g,SAT(),1.85,.07,'crew',.028,7,open_=.030,thick=.008,loose=.16),neckring(g,.064,.0,.016,K2()),cuffs(g,K2(),1.85,.038,.012),ob(g,K2(),.075,.014,.045))
N2['sequin_jacket']=lambda g:(T(g,SE(),1.8,.02,'crew',.022,6,open_=.045,thick=.006,loose=.14),tag(lambda:g.lapels(M(m2,'satin'))))
def shawl(mt,r):
    def f(g): tag(lambda:tube([Ps(p) for p in((-.075,-.165,-.02),(-.085,-.170,.12),(-.095,-.180,.26),(-.115,-.150,.40),(-.118,-.060,.505),(-.085,.055,.535),(0,.090,.535),(.085,.055,.535),(.118,-.060,.505),(.115,-.150,.40),(.095,-.180,.26),(.085,-.170,.12),(.075,-.165,-.02))],r,mt(),flat=.8),'spine')
    return f
N2['boa']=shawl(FU,.050); N2['shawl']=shawl(SAT,.052)
N2['overshirt']=lambda g:(T(g,FA(),1.8,-.05,'crew',.022,7,open_=.055,thick=.005,loose=.26),tag(lambda:g.collar(FA())),[pocket(g,sg*.095,.33,.05,.055,FA(),.034) for sg in(1,-1)],cuffs(g,FA(),1.78,.044,.007))
# --- spodky
N2['paperbag']=lambda g:(LO(g,FA(),wide=.045,off=.012,smooth=3),vol(g,FA(),.115,.165,.014,.030,20,.06,3),tag(lambda:g.belt(M(m2),z=.115,r=.009),'pelvis'),ribbon(g,Pp((0,ell(g.h,.115)[2]-ell(g.h,.115)[1]-.040,.112)),.040,M(m2),bone='pelvis'))
N2['palazzo']=lambda g:(LO(g,SAT(),hem=-.735,wide=.125,off=.010),tag(lambda:g.belt(SAT(),r=.010),'pelvis'))
N2['momjeans']=lambda g:(LO(g,DE(),hem=-.62,wide=.030,off=.013,smooth=3),[tag(lambda s=s,sg=sg:tube([g.h.pt('calf_'+s,Vector((g.h.h['foot_'+s][0]*.9+g.h.h['calf_'+s][0]*.1+.066*math.cos(a),g.h.h['foot_'+s][1]*.7+g.h.h['calf_'+s][1]*.3+.070*math.sin(a),-.615))) for a in[2*math.pi*k/16 for k in range(16)]],.014,M(m2,'denim'),cyclic=True),'shoe') for s,sg in(('l',1),('r',-1))])
N2['capri']=lambda g:(LO(g,FA(),hem=-.50,wide=.004,off=.007),)
N2['bermuda']=lambda g:(LO(g,FA(),hem=-.33,wide=.055,off=.011),tag(lambda:g.belt(M(m2),r=.010,buckle=GOLD('#d9b45a')),'pelvis'))
N2['bikeshorts']=lambda g:(LO(g,FA(),hem=-.27,off=.0045,smooth=1),pruhy_n(g,F2(),hem=-.25) if 0 else None)
N2['trackpants']=lambda g:(LO(g,M(m,'satin'),wide=.030,off=.012,smooth=3),pruhy_n(g,F2()))
N2['ruffleshorts']=lambda g:(LO(g,FA(),hem=-.12,wide=.05,off=.012,smooth=3),ribbon(g,Pp((0,ell(g.h,.10)[2]-ell(g.h,.10)[1]-.034,.10)),.036,M(m2,'satin'),bone='pelvis'),tag(lambda:g.belt(M(m2,'satin'),z=.11,r=.008),'pelvis'))
N2['leatherpants']=lambda g:LO(g,LE(),wide=.010,off=.008)
N2['sequinpants']=lambda g:(LO(g,SE(),wide=.060,off=.010),tag(lambda:g.belt(M(m2,'satin'),r=.009),'pelvis'))
N2['velvetpants']=lambda g:(LO(g,VE(),wide=.055,off=.009),)
N2['bubble']=lambda g:zv(g,SAT(),[(.125,0),(.04,.09),(-.06,.145),(-.15,.13),(-.19,.055)],14,.035)
N2['tulle_midi']=lambda g:(zv(g,SAT(),[(.125,0),(-.05,.075),(-.38,.13)],0,0),[sk2(g,TU(),.12,-.38-.02*i,.012,.20+.045*i,16+i*3,.045,.8,144,10,'ball',hide=False,thick=.0015) for i in range(1)],tag(lambda:g.belt(M(m2,'satin'),r=.009),'pelvis'))
N2['tulle_maxi']=lambda g:(sk2(g,SAT(),.125,-.71,0,.19,10,.03,.9,132,16,'ball'),sk2(g,TU(),.12,-.70,.015,.29,16,.04,.8,144,14,'ball',hide=False,thick=.0015),tag(lambda:g.belt(M(m2,'satin'),r=.009),'pelvis'))
N2['pleat_midi']=lambda g:SK(g,M(m,'satin'),z1=-.42,flare=.13,pleats=26,amp=.10,n=208)
N2['pleat_maxi']=lambda g:SK(g,M(m,'satin'),z1=-.69,flare=.17,pleats=28,amp=.10,n=224,rows=18)
N2['buttonskirt']=lambda g:(SK(g,DE(),z1=-.36,flare=.11),tag(lambda:[squish(Pp((0,ell(g.h,max(z,0))[2]-ell(g.h,max(z,0))[1]-.030-.11*(.125-z)/.485,z)),(.016,.010,.016),GOLD(),1) for z in(.07,.0,-.07,-.14,-.21,-.28)],'skirt'))
N2['wrapskirt']=lambda g:(sk2(g,FA(),.125,-.30,0,.11,0,0),sk2(g,FA(),.12,-.20,.010,.125,12,.06,1,132,8,hide=False),knot(g,.10,.11,.05,FA(),.034))
N2['kilt']=lambda g:(SK(g,FA(),z1=-.20,flare=.09,pleats=20,amp=.10,n=160),tag(lambda:g.belt(M('#2b2228'),r=.012,buckle=GOLD()),'pelvis'))
N2['fringeskirt']=lambda g:(SK(g,LE(),z1=-.12,flare=.075),tag(lambda:[tube([p,p+Vector((0,0,-.05)),p+Vector((0,0,-.10)),p+Vector((0,0,-.15))],.0045,LE(),res=3) for a in[2*math.pi*k/54 for k in range(54)] for w in[ell(g.h,.0)] for p in[Pp(((w[0]+.066)*math.cos(a),w[2]+(w[1]+.068)*math.sin(a),-.09))]],'skirt'))
N2['tiered_maxi']=lambda g:[sk2(g,FA(),*a,*b,w,.045,1,132,7,hide=True) for i,(a,b,w) in enumerate((((.125,-.12),(.0,.08),10),((-.11,-.40),(.065,.14),13),((-.385,-.70),(.125,.20),17)))]
# --- šaty
N2['teedress']=lambda g:(T(g,FA(),.6,.10,'crew',.014,5,loose=.10),sk2(g,FA(),.13,-.20,.012,.060,0,0),pocket(g,.062,.34,.055,.062,F2(),.028))
N2['skater']=lambda g:(T(g,FA(),1.3,.12,'crew',.010,4),sk2(g,FA(),.125,-.22,0,.17,10,.05,.85,132,10))
def boho(g): x=FA(); T(g,x,.24,.12,'v',.010,4); sleeves(g,x,BELL); N2['tiered_maxi'](g); tag(lambda:g.belt(M(m2),r=.010),'pelvis'); tag(lambda:tube([surf(g,xx,z,.022)[0] for xx,z in((-.045,.50),(-.03,.44),(0,.375),(.03,.44),(.045,.50))],.007,F2()),'spine')
N2['boho']=boho
N2['bubbledress']=lambda g:(strapless(g,SAT(),.12,.010,.388),N2['bubble'](g),ribbon(g,Pp((0,ell(g.h,.125)[2]-ell(g.h,.125)[1]-.046,.125)),.070,M(m2,'satin'),bone='pelvis'))
def vlec(g): x=SAT(); strapless(g,x,.12,.010,.39); zv(g,x,[(.125,0),(-.05,.06),(-.35,.12),(-.725,.25)],9,.04,'ball',150,20,vl=.42); tag(lambda:g.belt(M(m2,metal=1,rough=.28),r=.009),'pelvis'); strapsS(g,M(m2,metal=1,rough=.28),.004)
N2['traingown']=vlec
def capeg(g): x=SAT(); T(g,x,None,.12,'square',.010,3); SK(g,x,z1=-.72,flare=.17,pleats=8,amp=.06,curve=1.4,rows=18); R=[[Ps((r*math.cos(a),r*.8*math.sin(a)+.02,z)) for a in[-.25+(math.pi+.5)*j/60 for j in range(61)]] for z,r in((.50,.14),(.40,.20),(.20,.25),(-.10,.31),(-.40,.37),(-.62,.41))]; tag(lambda:loft(R,TU(m2),False,.0015),'spine'); neckring(g,.075,-.02,.008,GOLD(m3),-.02); tag(lambda:g.belt(GOLD(m3),r=.009),'pelvis')
N2['capegown']=capeg
def onesh(g): x=FA(); N2['one_shoulder'](g) if 0 else None; strapless(g,x,.12,.010,.388); tag(lambda:tube([surf(g,.085,.36,.014)[0],surf(g,.082,.42,.014)[0],Ps((.088,-.02,.545)),Ps((.088,.05,.535)),Ps((.08,.10,.44)),Ps((.075,.11,.36))],.024,x,flat=.45),'spine'); SK(g,x,z1=-.72,flare=.18,pleats=10,amp=.08,curve=1.3,rows=18); tag(lambda:g.belt(GOLD(),r=.009),'pelvis')
N2['onegown']=onesh
def rufg(g): x=SAT(); strapless(g,x,.12,.010,.388); [sk2(g,x,a,b,c,d,w,.055,1,144,6,'ball',hide=True) for a,b,c,d,w in((.125,-.06,0,.12,12),(-.05,-.24,.11,.18,15),(-.225,-.44,.165,.235,18),(-.425,-.72,.215,.30,21))]; 
N2['rufflegown']=rufg
def tea(g): x=FA(); T(g,x,.24,.12,'square',.010,3); sleeves(g,x,[(.0,.062),(.2,.074),(.42,.064)]); sk2(g,x,.125,-.34,0,.20,12,.04,.85,140,12); sk2(g,TU(m2),-.325,-.395,.20,.235,22,.05,1,144,6,'skirt',hide=False,thick=.0015); tag(lambda:g.belt(M(m2),r=.012),'pelvis'); ob(g,F2(),.408,.006,.012) if 0 else None
N2['teadress']=tea
def flap(g): x=SE(); T(g,x,None,.10,'v',.011,4); sk2(g,x,.13,-.10,.010,.035,0,0); tag(lambda:[tube([p,p+Vector((0,0,-.05)),p+Vector((0,0,-.10)),p+Vector((0,0,-.15))],.0045,F2(),res=3) for a in[2*math.pi*k/60 for k in range(60)] for w in[ell(g.h,.0)] for p in[Pp(((w[0]+.030)*math.cos(a),w[2]+(w[1]+.032)*math.sin(a),-.08))]],'skirt')
N2['flapper']=flap
def blzd(g): x=FA(); T(g,x,1.85,.10,'v',.018,6,loose=.08); sk2(g,x,.125,-.17,.008,.055,0,0,off=.018); tag(lambda:g.lapels(M(m2,'satin'))); tag(lambda:[squish(surf(g,sg*.045,z,.034)[0],(.018,.008,.018),GOLD(m3),1) for z in(.22,.16) for sg in(1,-1)],'spine'); tag(lambda:g.belt(x,r=.012,buckle=GOLD(m3)),'pelvis')
N2['blazerdress']=blzd
N2['corsetdress']=lambda g:(B['corset'](g),B['tutu'](g))
N2['offmini']=lambda g:(offsh_b(g,FA()),SK(g,FA(),z1=-.20,flare=.10),tag(lambda:g.belt(M(m2),r=.010),'pelvis'))
N2['knitmaxi']=lambda g:(T(g,KN(),1.9,.11,'turtle',.014,5,loose=.04),sk2(g,KN(),.125,-.66,.004,.175,0,0,1,120,16))
def dungdr(g): T(g,F2(),1.85,.05,'crew',.008,4,loose=.04); x=DE(); SK(g,x,z1=-.20,flare=.11); tag(lambda:garment(g.h,x,lambda c:.115<c.z<.34 and abs(c.x)<.075 and c.y<0,[((0,0,.115),(0,0,1),lambda c:abs(c.x)<.24 and c.z<.25),((0,0,.34),(0,0,1),lambda c:abs(c.x)<.24 and c.z>.25)]+[((s*.075,0,0),(1,0,0),lambda c:c.y<0 and .05<c.z<.45) for s in(1,-1)],.026,2,.006)); strapsS(g,x,.011); pocket(g,0,.24,.075,.065,x,.036); tag(lambda:[squish(surf(g,s*.066,.33,.036)[0],(.018,.010,.018),GOLD(m3),1) for s in(1,-1)],'spine')
N2['dungareeskirt']=dungdr
N2['romper']=lambda g:(T(g,FA(),.24,.12,'v',.011,4),sleeves(g,FA(),FLUT,8,.08),LO(g,FA(),hem=-.15,wide=.06,off=.011),tag(lambda:g.belt(M(m2),r=.011),'pelvis'))
N2['boilersuit']=lambda g:(T(g,DE(),1.7,.11,'crew',.015,5,loose=.05),tag(lambda:g.collar(DE())),LO(g,DE(),hem=-.64,wide=.045,off=.014,smooth=3),tag(lambda:g.belt(M(m2),r=.012,buckle=GOLD('#d9b45a')),'pelvis'),tag(lambda:g.buttons(GOLD(m3),[.42,.35,.28,.21],.024)),[pocket(g,sg*.062,.34,.048,.05,DE(),.026) for sg in(1,-1)])
N2['tracksuit']=lambda g:(N2['trackpants'](g),T(g,SAT(),1.86,.0,'turtle',.018,6,loose=.14),tag(lambda:tube([surf(g,0,z,.028)[0] for z in(.50,.42,.34,.24,.14,.06)],.004,M(m3,metal=1,rough=.3)),'spine'),ob(g,F2(),.30,.010,.024))
N2['pjset']=lambda g:(B['pj_top'](g),LO(g,FA(),wide=.050,off=.010,smooth=3))
N2['pjshortset']=lambda g:(N2['cami_lace'](g),LO(g,SAT(),hem=-.12,wide=.06,off=.011,smooth=3))
def slit(g): x=SAT(); T(g,x,None,.12,'v',.010,4); sk2(g,x,.125,-.72,0,.15,8,.04,1.2,144,18,hilo=.50); tag(lambda:g.belt(GOLD(),r=.009),'pelvis'); 
N2['slitgown']=slit
N2['sunstrap']=lambda g:(strapless(g,FA(),.12,.010,.385),strapsS(g,FA(),.010),sk2(g,FA(),.125,-.24,0,.15,11,.05,.9,132,10),tag(lambda:g.buttons(M(m2),[.34,.28,.22,.17],.020)),tag(lambda:g.belt(FA(),r=.010),'pelvis'))
N2['polodress']=lambda g:(N2['polo'](g),SK(g,FA(),z1=-.18,flare=.10,pleats=16,amp=.10,n=160),tag(lambda:g.belt(F2(),r=.010),'pelvis'))
N2['tulledress']=lambda g:(strapless(g,SAT(),.12,.010,.388),strapsS(g,SAT(),.006),N2['tulle_midi'](g))
N2['longsleevegown']=lambda g:(T(g,SE(),1.88,.12,'crew',.011,4),N2['tulle_maxi'](g))
N2['fauxfurdress']=lambda g:(T(g,VE(),1.85,.12,'v',.011,4),SK(g,VE(),z1=-.24,flare=.12),furtrim(g,-.24,.024,M(m2,'fur'),.125),furtrim(g,.0,.0001,M(m2,'fur'),0) if 0 else None,cuffs(g,M(m2,'fur'),1.82,.040,.018),tag(lambda:g.belt(M(m2,'satin'),r=.010),'pelvis'))
# --- boty
SHN=lambda g,mt,so,**q:SH(g,mt,so,**q)
def heels(g,mt,strap=0): 
    SH(g,mt,kind='pump'); tag(lambda:[cyl(tuple(q)[:2]+(q.z-.030,),.012,.045,mt,.004) for s in 'lr' for q in[g.h.pt('foot_'+s,Vector(g.h.h['foot_'+s])+Vector((0,.030,-.062)))]],'shoe'); 
    if strap: strapf(g,mt,-.004,.0055)
N2['glitterflats']=lambda g:(SH(g,SE(),kind='pump'),tag(lambda:[squish(g.h.pt('foot_'+s,Vector(g.h.h['foot_'+s])+Vector((0,-.098,-.036))),(.034,.016,.020),M(m2,'satin'),.8) for s in 'lr'],'shoe'))
N2['bowflats']=lambda g:(SH(g,SAT(),kind='pump'),tag(lambda:[[squish(q+Vector((e*.013,0,0)),(.026,.014,.020),M(m2,'satin'),.8,(0,-e*.3,0)) for e in(1,-1)] for s in 'lr' for q in[g.h.pt('foot_'+s,Vector(g.h.h['foot_'+s])+Vector((0,-.098,-.030)))]],'shoe'))
N2['platform']=lambda g:(SH(g,FA(),M(m2)),[tag(lambda:[squish(g.h.pt('foot_'+s,Vector(g.h.h['foot_'+s])+Vector((0,-.036,-.076))),(.098,.225,.040),M(m2),.45) for s in 'lr'],'shoe')],strapf(g,F2(),.010,.004))
N2['cowboy']=lambda g:(SH(g,M(m,rough=.35),M('#3a2418')),shaft(g,M(m,rough=.35),-.50,.018),soles(g,M('#3a2418')),tag(lambda:[tube([g.h.pt('calf_'+s,Vector((c.x+.066*math.cos(a),c.y+.070*math.sin(a),-.50+.018*math.cos(2*a)))) for a in[2*math.pi*k/18 for k in range(18)] for c in[Vector((g.h.h['calf_'+s][0]*.62+g.h.h['foot_'+s][0]*.38,g.h.h['calf_'+s][1]*.62+g.h.h['foot_'+s][1]*.38,0))]],.007,M(m2),cyclic=True) for s in 'lr'],'shoe'))
N2['laceboots']=lambda g:(SH(g,M(m,rough=.4),M('#1d1a20'),'boot'),soles(g,M(m2)),tag(lambda:[tube([q+Vector((-.018,0,0)),q+Vector((-.006,-.006,.0)),q+Vector((.006,-.006,.0)),q+Vector((.018,0,0))],.0035,M(m3)) for s in 'lr' for i in range(5) for q in[g.h.pt('foot_'+s,Vector(g.h.h['foot_'+s])+Vector((0,-.056-.008*max(0,1-i),-.02+.030*i)))]],'shoe'))
N2['clogs']=lambda g:(SH(g,M(m,rough=.35),M('#c99a66')),soles(g,M('#c99a66')),tag(lambda:[squish(g.h.pt('foot_'+s,Vector(g.h.h['foot_'+s])+Vector((e*.040,-.050,-.030))),(.010,.012,.012),GOLD(),1) for s in 'lr' for e in(1,-1)],'shoe'))
def flipf(g): soles(g,M(m2)); tag(lambda:[tube([g.h.pt('foot_'+s,Vector((c.x+dx,c.y+dy,-.80+dz))) for dx,dy,dz in((e*.046,-.040,-.012),(e*.036,-.060,.018),(e*.018,-.090,.016),(0,-.120,-.004))],.007,M(m,rough=.4)) for s in 'lr' for e in(1,-1) for c in[Vector(g.h.h['foot_'+s])]],'shoe')
N2['flipflops']=flipf
N2['wedges']=lambda g:(SH(g,FA(),kind='pump'),tag(lambda:[squish(g.h.pt('foot_'+s,Vector(g.h.h['foot_'+s])+Vector((0,-.036,-.076))),(.094,.215,.036),M(m2,'knit'),.45) for s in 'lr'],'shoe'),strapf(g,FA(),.004,.005),strapf(g,FA(),.026,.005),strapf(g,FA(),.050,.005))
N2['moccasins']=lambda g:(SH(g,VE(),M(m2)),tag(lambda:[squish(g.h.pt('foot_'+s,Vector(g.h.h['foot_'+s])+Vector((0,-.080,-.028))),(.046,.030,.014),M(m2,'velvet'),.7,(.3,0,0)) for s in 'lr'],'shoe'))
N2['overknee']=lambda g:(SH(g,VE(),M(m2)),shaft(g,VE(),-.26,.010))
N2['sockshoes']=lambda g:(SH(g,FA(),M(m2),sock=M(m2,'knit')),soles(g,M(m2)))
N2['slippers']=lambda g:(soles(g,M(m2,'fur')),tag(lambda:[squish(g.h.pt('foot_'+s,Vector(g.h.h['foot_'+s])+Vector((0,-.070,-.040))),(.110,.075,.055),FU(),.9) for s in 'lr'],'shoe'))
N2['legwarmers']=lambda g:(tag(lambda:garment(g.h,KN(),lambda c:-.735<c.z<-.40,[((0,0,-.40),(0,0,1),lambda c:c.z<-.3),((0,0,-.735),(0,0,1),lambda c:c.z<-.6)],.014,3,.006)),g.hide.append(lambda c:-.70<c.z<-.43))
N2['thighhighs']=lambda g:(socks(-.20,F,.0045)(g),)
def frill(g): socks(-.645,'knit',.006)(g); tag(lambda:[tube([g.h.pt('foot_'+s,Vector((c.x+(.044+.006*math.sin(k*2.1))*math.cos(a),c.y+(.050+.006*math.sin(k*2.1))*math.sin(a)+.006,-.655))) for k in range(24) for a in[2*math.pi*k/24]],.009,F2(),cyclic=True) for s in 'lr' for c in[Vector(g.h.h['foot_'+s])]],'shoe')
N2['frillsocks']=frill
# --- krk, ruce
N2['layered']=lambda g:tag(lambda:(tube(nk(g,9,.44),.0028,GOLD(m)),tube(nk(g,9,.41),.0028,GOLD(m)),tube(nk(g,9,.375),.0028,GOLD(m)),squish(nk(g,9,.41)[4]+Vector((0,-.006,-.012)),(.016,.008,.020),M(m2,rough=.06),1),squish(nk(g,9,.375)[4]+Vector((0,-.006,-.014)),(.022,.008,.022),GOLD(m),1)),'spine')
N2['heartneck']=lambda g:tag(lambda:(tube(nk(g,9,.41),.003,GOLD(m)),[squish(nk(g,9,.41)[4]+Vector((sg*.009,-.008,-.010)),(.026,.012,.026),M(m2,rough=.12),1) for sg in(1,-1)],squish(nk(g,9,.41)[4]+Vector((0,-.008,-.024)),(.025,.012,.025),M(m2,rough=.12),.9,(0,.785,0))),'spine')
N2['ruffcollar']=lambda g:(neckring(g,.066,.010,.016,FA(),-.01),tag(lambda:[squish(g.h.pt('neck_01',Vector(g.h.h['neck_01'])+Vector((.080*math.cos(a),.076*math.sin(a)-.012,.008-.008*math.sin(a)))),(.034,.034,.026),FA(),.9,n=10) for a in[2*math.pi*k/20 for k in range(20)]],'spine'),ribbon(g,surf(g,0,.458,.050)[0],.032,M(m2,'satin'),tails=False))
N2['bigbow']=lambda g:ribbon(g,surf(g,0,.44,.045)[0],.085,SAT(),M(m2,'satin'))
def tri(g): neckring(g,.072,-.008,.022,KN(),-.02); tag(lambda:[squish(surf(g,0,.435-.028*i,.036+.002*i)[0],(.17-.030*i,.030,.055),KN(),.8) for i in range(5)],'spine'); tag(lambda:[squish(surf(g,x,z,.045)[0],(.010,.010,.030),K2(),1,n=8) for x,z in((-.05,.375),(-.03,.345),(0,.30),(.03,.345),(.05,.375))],'spine')
N2['triscarf']=tri
N2['watch']=lambda g:tag(lambda:[(tube([g.h.pt('lowerarm_l',p+(a*math.cos(q)+b*math.sin(q))*.032) for q in[2*math.pi*k/14 for k in range(14)]],.0085,M(m,rough=.4),cyclic=True,flat=.5),squish(g.h.pt('lowerarm_l',p+Vector((0,-.036,.0))),(.030,.012,.030),GOLD(),.7),squish(g.h.pt('lowerarm_l',p+Vector((0,-.042,.0))),(.022,.006,.022),M('#fffaf5',rough=.1),.9)) for p,d in[g.arm('l',1.84)] for a in[d.orthogonal().normalized()] for b in[d.cross(a)]],'sleeve')
N2['gloves_lace']=lambda g:(gloves(1.60,'tulle')(g) if 0 else gloves(1.60,F)(g),cuffs(g,F2(),1.62,.036,.010))
N2['armwarmers']=lambda g:tag(lambda:garment(g.h,KN(),lambda c:abs(c.x)>.2 and c.z<.5 and all((c-g.arm(s,1.05)[0]).dot(g.arm(s,1.05)[1])>0 and (c-g.arm(s,1.97)[0]).dot(g.arm(s,1.97)[1])<0 for s in('l' if c.x>0 else 'r',)),[(g.arm(s,t)[0],g.arm(s,t)[1],lambda c,sg=sg:c.x*sg>.17 and c.z<.5) for s,sg in(('l',1),('r',-1)) for t in(1.05,1.97)],.010,2,.004,groups=('body',)))
# --- na hlavu
def cowb(g): R=HR(g,dz=.078,rx=.02); L=[[R@Vector(((r*math.cos(a)),(r*.92*math.sin(a)),z+.075*max(0,abs(math.cos(a)))**3*q)) for a in[2*math.pi*j/60 for j in range(60)]] for r,z,q in((.215,-.014,1),(.17,-.010,.55),(.104,.0,0),(.102,.03,0),(.094,.07,0),(.080,.092,0),(.045,.088,0),(.004,.080,0))]; loft(L,M(m,'velvet'),True,.005); L_(R,[(.1065,.004),(.1075,.008),(.1055,.022),(.103,.024)],M(m2,rough=.4)); Q_(R,(0,-.106,.014),(.022,.010,.016),GOLD('#e3bb63'),.8)
def fedora(g): R=HR(g,dz=.072,rx=.03); L_(R,[(.192,-.012),(.196,-.007),(.15,-.004),(.106,.002),(.103,.03),(.095,.066),(.075,.084),(.04,.076),(.004,.074)],M(m,'velvet')); L_(R,[(.1075,.004),(.1085,.008),(.1055,.030),(.102,.032)],M(m2,'satin'))
def cloche(g): R=HR(g,dz=.040,rx=-.02); L_(R,[(.150,-.022),(.152,-.018),(.138,.004),(.132,.022),(.122,.062),(.096,.092),(.05,.108),(.004,.112)],M(m,'velvet')); L_(R,[(.1375,.008),(.139,.012),(.1345,.028),(.132,.030)],M(m2,'satin')); fl(R,(.115,-.075,.030),.05,M(m2),M(m3))
def turban(g): R=HR(g,dz=.034,rx=-.20); L_(R,[(.137,-.008),(.142,.010),(.136,.040),(.118,.072),(.080,.094),(.004,.102)],SAT()); [tube([R@Vector((.139*math.cos(a)*c,.139*math.sin(a)*c,z)) for a,z,c in[(math.pi*(1.05+.9*t),.004+.070*math.sin(t*math.pi)*(1 if s>0 else .45),1-.10*math.sin(t*math.pi)) for t in np.linspace(0,1,12)]],.013,SAT()) for s in(1,-1)]; Q_(R,(0,-.146,.026),(.036,.026,.050),M(m2,metal=1,rough=.3),.9)
def veil(g): R=HR(g,dy=.0,dz=.080,rx=-.25); [fl(R,(.118*math.cos(a),.118*math.sin(a),.006),.040,M(m2),M(m3)) for a in[math.pi*(1.15+.7*k/6) for k in range(7)]]; c=g.Hd()@(g.fO+Vector((0,.10,.06))); L=[[c+Vector((r*math.cos(a),.03+r*.30*math.sin(a),-z)) for a in np.linspace(0,math.pi,40)] for z,r in((0,.10),(.08,.14),(.20,.17),(.36,.20),(.50,.22))]; loft(L,TU(),False,.0015)
def visor(g): R=HR(g,dz=.050,rx=-.06); L_(R,[(.132,-.008),(.134,.0),(.133,.026),(.130,.030)],M(m2,F)); Q_(R,(0,-.155,-.002),(.21,.165,.014),M(m,rough=.35),.9,(.12,0,0))
def phones(g): R=HR(g,dz=.0); tube([R@Vector((.143*math.cos(a),.0,.022+.128*math.sin(a))) for a in np.linspace(.05,math.pi-.05,20)],.010,M(m,rough=.3)); [Q_(R,(sg*.142,-.002,-.010),(.040,.080,.080),M(m,rough=.35),.8) for sg in(1,-1)]; [Q_(R,(sg*.160,-.002,-.010),(.014,.052,.052),M(m2,rough=.3),1) for sg in(1,-1)]
def pearlpins(g): R=HR(g); [[Q_(R,(.112+.004*k,-.070+.020*k,.050-.018*j+.004*k),(.014,.014,.014),M(m,rough=.12),1,n=10) for k in range(4)] for j in range(2)]
def scrunch(g): R=HR(g,dy=.02,dz=.120,rx=-.2); [Q_(R,(.036*math.cos(a),.036*math.sin(a),.0),(.036,.036,.030),SAT(),1,n=12) for a in[2*math.pi*k/11 for k in range(11)]]; Q_(R,(0,0,.026),(.070,.070,.062),M('#808080','hair'),1)
def halo(g): R=HR(g,dy=-.0,dz=.052,rx=-.30); tube(ringpts(R,.134,0,26,math.pi*1.0,math.pi*2.0),.006,GOLD(m)); [tube([R@Vector((.134*math.cos(a),.134*math.sin(a),0)),R@Vector((.155*math.cos(a),.155*math.sin(a),.020*q)),R@Vector((.178*math.cos(a),.178*math.sin(a),.040*q)),R@Vector((.195*math.cos(a),.195*math.sin(a),.055*q))],.0035,GOLD(m)) for i in range(13) for a in[math.pi*(1.02+.96*i/12)] for q in[1+.6*(i%2)]]
def bonnet(g): R=HR(g,dz=.036,rx=-.35); L_(R,[(.150,-.010),(.152,-.004),(.140,.010),(.136,.030),(.120,.066),(.088,.094),(.004,.108)],M(m,'knit')); [Q_(R,(sg*.080,.0,.105),(.040,.022,.050),M(m,'knit'),1,(0,sg*.3,0)) for sg in(1,-1)]
def mask(g):
    H=g.Hd()
    for sg in(1,-1):
        p,n=g.on(sg*(g.eyex+.001),g.eyez); C=p+n*.015; a=n.cross(Vector((0,0,1))).normalized(); a=a if a.x>0 else -a; b=Vector((0,0,1)); tube([H@(C+a*(.040*math.cos(t))+b*(.030*math.sin(t)+(.018*max(0,math.cos(t)*sg)**2 if math.sin(t)>0 else 0))) for t in np.linspace(0,2*math.pi,25)[:-1]],.0085,M(m,'sequin'),cyclic=True); q=C+a*(sg*.040)+b*.034; [Q_(H,q+a*(sg*.012*k)+b*(.018*k),(.014,.008,.044),M(m2,'fur'),1,(0,sg*(.3+.15*k),0),n=10) for k in range(3)]
H2.update(cowboyhat=cowb,fedora=fedora,cloche=cloche,turban=turban,visor=visor,headphones=phones,pearlpins=pearlpins,halo=halo,bearbeanie=bonnet,mask=mask)
