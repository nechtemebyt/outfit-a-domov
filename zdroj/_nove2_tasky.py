R2={}
def umb():
    lathe([(.004,-.34),(.016,-.30),(.030,-.14),(.034,-.05),(.012,-.03)],M(m,F),wob=lambda b,z:1+.10*math.sin(b*8)); lathe([(.0345,-.12),(.0345,-.105)],M(m2),cap=False); tube([(0,0,-.38),(0,0,-.30),(0,0,-.10),(0,0,.01)],.005,M('#c99a66')); tube([(0,0,-.02),(0,0,.015),(0,.012,.035),(0,.034,.036),(0,.042,.014)],.009,M('#c99a66'))
def tocit(f,Mx):
    def h():
        b=set(bpy.context.scene.objects); f(); bpy.context.view_layer.update()
        for o in bpy.context.scene.objects:
            if o not in b: o.matrix_world=Mx@o.matrix_world
    return h
RZ=Matrix.Rotation(math.pi/2,4,'Z')
def popc(): 
    lathe([(.045,-.10),(.065,.05),(.063,.05)],M(m),cap=True); [box((.058*math.cos(a),.058*math.sin(a),-.025),(.012,.012,.15),M(m2),.002,a) for a in np.arange(0,6.2,.785)]; r=__import__('random').Random(2)
    for i in range(26): a=i*2.4; q=.052*math.sqrt((i%13)/13); squish((q*math.cos(a),q*math.sin(a),.055+.022*(1-q/.06)+(.018 if i>12 else 0)),(.028,.026,.024),M('#fff3cf'),1,n=8)
def icec(): lathe([(.004,-.12),(.034,.0),(.033,.0)],M('#d9a25e','knit'),cap=True); squish((0,0,.022),(.080,.080,.070),M(m),1); squish((0,0,.072),(.064,.064,.056),M(m2),1); squish((0,0,.108),(.022,)*3,M('#d63c50',rough=.15),1)
def shop(): 
    for x,c,s in((-.03,m,1),(.045,m2,.8)): box((x,x*.4,-.20*s-.03),(.17*s,.09*s,.22*s),M(c),.004); tube([(x-.04*s,x*.4,-.10*s-.02),(x-.03*s,x*.4,.0),(x+.03*s,x*.4,.0),(x+.04*s,x*.4,-.10*s-.02)],.004,M('#fffaf5'))
def mic(): between((0,0,-.10),(0,0,.06),.013,M(m,metal=1,rough=.3)); squish((0,0,.085),(.052,.052,.056),M(m2,metal=1,rough=.35),1); tube([(.0235*math.cos(a),.0235*math.sin(a),.062) for a in np.arange(0,6.2,.52)],.004,GOLD('#e3bb63'),cyclic=True)
def bottle(): lathe([(.030,-.12),(.033,-.11),(.033,.04),(.020,.06),(.018,.075)],M(m,rough=.15)); lathe([(.021,.072),(.021,.10),(.012,.104),(.004,.104)],M(m2)); lathe([(.0338,-.06),(.0338,-.01)],M(m2),cap=False)
def racket(): tube([(.105*math.cos(a),0,.26+.135*math.sin(a)) for a in np.linspace(0,2*math.pi,33)[:-1]],.008,M(m,rough=.3),cyclic=True); tube([(0,0,-.10),(0,0,.0),(0,0,.06),(0,0,.125)],.010,M(m2)); [between((x,0,.26-.13*math.sqrt(max(0,1-(x/.105)**2))),(x,0,.26+.13*math.sqrt(max(0,1-(x/.105)**2))),.0016,M('#fffaf5')) for x in np.arange(-.08,.09,.02)]; [between((-.10*math.sqrt(max(0,1-(z/.135)**2)),0,.26+z),(.10*math.sqrt(max(0,1-(z/.135)**2)),0,.26+z),.0016,M('#fffaf5')) for z in np.arange(-.11,.12,.022)]
def spark(): between((0,0,-.12),(0,0,.16),.003,M('#8a8f98')); [between((0,0,.19),(.075*math.cos(a)*math.cos(b),.075*math.sin(a)*math.cos(b),.19+.075*math.sin(b)),.0022,M(m if (i+j)%2 else m2,emit=2.6)) for i,a in enumerate(np.arange(0,6.2,.6)) for j,b in enumerate((-.7,0,.7))]; squish((0,0,.19),(.022,)*3,M('#fff6d8',emit=3),1)
def fan(): 
    A_=np.linspace(.35,math.pi-.35,17); v=[]; 
    for a in A_: v+=[(.05*math.cos(a),.004*(1 if 0 else 0),.05*math.sin(a)-.02),(.19*math.cos(a),0,.19*math.sin(a)-.02)]
    v=[(x,y+(.008 if (i//2)%2 else -.008)*(i%2),z) for i,(x,y,z) in enumerate(v)]; o=mesh([Vector(p) for p in v],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(16)],M(m,'satin'),False); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.002; [between((0,0,-.04),(.055*math.cos(a),0,.055*math.sin(a)-.02),.0035,M(m2)) for a in A_[::2]]; tube([(.19*math.cos(a),0,.19*math.sin(a)-.02) for a in A_],.005,M(m2))
def flowerb(): lathe([(.10,-.30),(.105,-.28),(.09,-.16),(.088,-.16)],M(m,'knit'),cap=True); tube([(-.09,0,-.17),(-.08,0,-.05),(-.04,0,.0),(.04,0,.0),(.08,0,-.05),(.09,0,-.17)],.008,M(m)); [flower3(Vector((.06*math.cos(a),.06*math.sin(a),-.145)),.055,M([m2,m3][i%2]),M('#ffe3a1')) for i,a in enumerate(np.arange(0,6.2,1.05))]; flower3(Vector((0,0,-.12)),.06,M(m2),M('#ffe3a1'))
def bucketbag(): lathe([(.080,-.30),(.088,-.29),(.100,-.13),(.098,-.13)],M(m,rough=.42),cap=True); lathe([(.1025,-.165),(.1025,-.150)],M(m2),cap=False); tube([(-.10,0,-.14),(-.08,0,-.04),(-.03,0,.0),(.03,0,.0),(.08,0,-.04),(.10,0,-.14)],.007,M(m,rough=.42)); [squish((.0,-.102,-.18-.02*i),(.014,.010,.022),GOLD(),1) for i in range(2)]
def baguette(): squish((0,0,-.13),(.26,.06,.11),M(m,rough=.35),.35); tube([(-.115,0,-.09),(-.08,0,-.02),(-.03,0,.0),(.03,0,.0),(.08,0,-.02),(.115,0,-.09)],.009,M(m,rough=.35)); squish((0,-.034,-.13),(.040,.010,.030),GOLD(),.5)
def straw(): lathe([(.10,-.32),(.13,-.30),(.17,-.12),(.168,-.12)],M(m,'knit'),cap=True); [tube([(-.07,s*.05,-.13),(-.06,s*.03,.01),(.06,s*.03,.01),(.07,s*.05,-.13)],.008,M(m2)) for s in(1,-1)]; [squish((x,-.150,-.20),(.030,.012,.030),M(m2),1) for x in(-.03,.0,.03)]
def phone(): box((0,-.01,-.0),(.062,.010,.125),M(m,rough=.2),.006); box((0,-.0155,-.0),(.054,.002,.112),M('#bfe3f5',emit=.6),.002); [cyl((x,-.004,.045),.008,.008,M(m2)).__setattr__('rotation_euler',(1.57,0,0)) for x in(-.015,.008)]
def lunch(): box((0,0,-.12),(.20,.10,.13),M(m,rough=.4),.018); box((0,-.052,-.12),(.03,.008,.03),GOLD('#e3bb63'),.004); tube([(-.05,0,-.055),(-.045,0,.0),(.045,0,.0),(.05,0,-.055)],.008,M(m2)); squish((0,-.052,-.12),(.09,.006,.07),M(m2),.6)
R2.update(umbrella=umb,popcorn=popc,icecream=icec,shopping=shop,microphone=mic,bottle=bottle,racket=tocit(racket,RZ@Matrix.Rotation(math.pi,4,'X')),sparkler=spark,fan=tocit(fan,RZ),flowerbasket=flowerb,bucketbag=bucketbag,baguettebag=baguette,strawbag=straw,phone=tocit(phone,RZ),lunchbox=lunch)
