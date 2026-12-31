# věci do ruky
G1='#7fb86f'
def flower3(p,s,c1,c2,out=Vector((0,-.3,1))):
    out=out.normalized(); a=out.orthogonal().normalized(); b=out.cross(a)
    for i in range(6): t=i*math.pi/3; squish(p+(a*math.cos(t)+b*math.sin(t))*s*.42,(s*.56,)*3,c1,1,n=10)
    squish(p+out*s*.2,(s*.42,)*3,c2,1,n=10)
def basket():
    lathe([(.085,-.30),(.115,-.29),(.13,-.20),(.128,-.19),(.10,-.21)],M(m,'knit'),cap=True); tube([(-.125,0,-.20),(-.115,0,-.08),(-.06,0,.0),(.06,0,.0),(.115,0,-.08),(.125,0,-.20)],.009,M(m)); squish((0,0,-.195),(.23,.23,.04),M(m2,F),.9); squish((.05,-.02,-.16),(.06,)*3,M('#e0555a',rough=.25),1); squish((-.04,.03,-.16),(.055,)*3,M('#f2c14e',rough=.3),1); squish((-.01,-.06,-.15),(.05,.05,.15),M('#d99a5a'),.8,(.4,.3,0))
def bouquet():
    lathe([(.018,-.16),(.024,-.02),(.05,.05),(.085,.10)],M(m3,'satin'),cap=False)
    for i in range(11): a=i*2.4; r=.068*math.sqrt(i/11); flower3(Vector((r*math.cos(a),r*math.sin(a),.135-r*.5)),.052,M([m,m2][i%2]),M('#ffe3a1'),Vector((math.cos(a)*r*6,math.sin(a)*r*6,1)))
    for i in range(6): a=i*1.05; squish((.085*math.cos(a),.085*math.sin(a),.09),(.05,.022,.06),M(G1),.9,(0,.5,a),n=10)
    for s in(1,-1): squish((s*.02,-.03,-.05),(.035,.012,.025),M(m2,'satin'),.8)
def gift(): box((0,0,-.10),(.17,.14,.13),M(m),.008); box((0,0,-.10),(.176,.030,.135),M(m2,'satin'),.003); box((0,0,-.10),(.030,.146,.135),M(m2,'satin'),.003); [squish((s*.028,0,-.020),(.05,.022,.035),M(m2,'satin'),.8,(0,-s*.4,0)) for s in(1,-1)]
def coffee(): lathe([(.026,-.05),(.036,.05),(.036,.052),(.030,.05)],M(m2)); lathe([(.031,-.022),(.0345,-.022),(.0375,.022),(.034,.022)],M(m,F),cap=False); lathe([(.039,.05),(.039,.058),(.032,.064),(.004,.064)],M(m))
def baloon2():
    for i,(x,z,c) in enumerate(((0,.62,m),(.12,.54,m2),(-.11,.52,m3))): squish((x,0,z),(.17,.17,.20),M(c,rough=.15),1); tube([(0,0,0),(x*.3,0,z*.3),(x*.7,0,z*.55),(x,0,z-.10)],.0025,M('#fffaf5'))
def candy(): tube([(0,0,-.13),(0,0,-.03),(0,0,.05),(0,0,.085)],.0055,M('#fffaf5')); [tube([(r*math.cos(a),0,.125+r*math.sin(a)) for a in[2*math.pi*k/12 for k in range(12)]],.010,M([m,m2][i%2],rough=.2),cyclic=True) for i,r in enumerate((.046,.030,.014))]
def sportb(): squish((0,0,-.20),(.36,.17,.18),M(m,F),.45); [tube([(x,s*.05,-.13),(x*.8,s*.03,-.02),(-x*.8,s*.03,-.02) if 0 else (x*.4,s*.02,.0),(0,s*.02,.0)],.008,M(m2)) for x in(-.09,.09) for s in(1,-1)]; squish((0,-.088,-.20),(.13,.02,.07),M(m2),.5); [box((x,0,-.20),(.018,.176,.186),M(m2),.006) for x in(-.10,.10)]
def teddy(): 
    x=M(m,'fur'); squish((0,0,-.11),(.12,.10,.14),x,1); squish((0,-.01,.0),(.12,.11,.11),x,1); [squish((s*.05,0,.05),(.045,.03,.045),x,1) for s in(1,-1)]; squish((0,-.062,-.012),(.05,.03,.038),M(m2),1); [squish((s*.022,-.060,.016),(.011,.008,.012),M('#2a171c',rough=.1),1) for s in(1,-1)]; squish((0,-.078,-.004),(.014,.010,.010),M('#2a171c'),1); [squish((s*.068,-.01,-.09),(.05,.05,.085),x,1,(0,s*.5,0)) for s in(1,-1)]; [squish((s*.04,-.03,-.18),(.055,.07,.06),x,1) for s in(1,-1)]
def camera(): box((0,0,-.03),(.12,.05,.08),M(m,rough=.4),.012); cyl((0,-.024,-.03),.028,.03,M(m2,rough=.3)).rotation_euler.x=math.pi/2; squish((0,-.055,-.03),(.034,.006,.034),M('#2a2f3d',rough=.05),1); box((-.03,0,.016),(.035,.03,.018),M(m2,rough=.4),.004)
def drum(): lathe([(.045,-.07),(.050,.0),(.045,.05),(.03,.055)],M('#ffe9c0',emit=.5)); cyl((0,0,.05),.05,.012,M(m)); cyl((0,0,-.082),.05,.012,M(m)); tube([(-.03,0,.06),(-.025,0,.10),(.025,0,.10),(.03,0,.06)],.004,M(m)); [between((.048*math.cos(a),.048*math.sin(a),-.07),(.048*math.cos(a),.048*math.sin(a),.05),.0035,M(m)) for a in(0,1.57,3.14,4.71)]
def ynmat(): o=cyl((0,0,-.10),.06,.42,M(m,F)); o.rotation_euler.y=math.pi/2; o.location=(-.21,0,-.08); [lathe([(.062,0),(.064,.005),(.064,.025),(.062,.03)],M(m2),cap=False).__setattr__('matrix_world',Matrix.Translation((x,0,-.08))@Matrix.Rotation(math.pi/2,4,'Y')) for x in(-.12,.09)]
def books3(): [box((.0,.0,-.12+i*.036),(.17,.13-.006*i,.034),M(c),.004,.05*i) for i,c in enumerate((m,m2,m3))]
for k,f in dict(basket=basket,bouquet=bouquet,gift=gift,coffee=coffee,balloons=baloon2,candy=candy,sportbag=sportb,teddy=teddy,camera=camera,lantern=drum,yogamat=ynmat,books=books3).items():
    try: rigid(k,f)
    except Exception as e: import traceback; print('CHYBA',k,e); traceback.print_exc(limit=-3)
