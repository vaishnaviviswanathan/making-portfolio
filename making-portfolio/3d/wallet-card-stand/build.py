import math, cadquery as cq
# ---- parameters (mm) ----
L,W,T,R = 85.0,54.0,2.0,3.0          # card
SKIN = 0.5                           # living hinge skin, on the print bed
HW, HW_LIP = 2.5, 3.5                # hinge groove widths
K = 0.6                              # cut gap around the flap
LIP = 7.0                            # lip length
NOTCH_W = 16.0                       # cable notch in lip
RAIL = 10.6                          # flap starts this far from each long edge
XP0 = 21.0                           # P hinge start (backrest hinge)
A = 22.0                             # backrest, hinge centre to hinge centre
EAR_W, EAR_L = 6.6, 3.0
REAR = 2.5                           # solid bar at rear edge
THETA = 63.0                         # target viewing angle

xPc = XP0 + HW/2
xA1 = xPc + A - HW/2                 # apex hinge start
xE  = L - REAR - K                   # flap end
B   = xE - (xA1 + HW/2)
c = math.cos(math.radians(THETA))
C = (2*A*c + math.sqrt((2*A*c)**2 - 4*(A*A - B*B)))/2
xQ = xPc + C
Qang = math.degrees(math.asin(A*math.sin(math.radians(THETA))/B))
y0, y1 = RAIL, W - RAIL
print(f"A={A} B={B:.2f} C={C:.2f}  foot X={xQ:.2f}  angles P={THETA} Q={Qang:.1f} apex={180-THETA-Qang:.1f}")
print(f"backrest top height {A*math.sin(math.radians(THETA)):.1f} mm, floor depth {xPc-(LIP+HW_LIP/2):.1f} mm")

card = cq.Workplane("XY").box(L,W,T,centered=False).edges("|Z").fillet(R)
def cut_poly(wp, pts):
    return wp.cut(cq.Workplane("XY").polyline(pts).close().extrude(T+2).translate((0,0,-1)))
# U-shaped gap around flap (+ears)
u = [(XP0,y0-K),(xE-EAR_L-K,y0-K),(xE-EAR_L-K,y0-EAR_W-K),(xE+K,y0-EAR_W-K),
     (xE+K,y1+EAR_W+K),(xE-EAR_L-K,y1+EAR_W+K),(xE-EAR_L-K,y1+K),(XP0,y1+K),
     (XP0,y1),(xE-EAR_L,y1),(xE-EAR_L,y1+EAR_W),(xE,y1+EAR_W),(xE,y0-EAR_W),
     (xE-EAR_L,y0-EAR_W),(xE-EAR_L,y0),(XP0,y0)]
card = cut_poly(card,u)
def box(x0,x1,ya,yb,z0,z1):
    return cq.Workplane("XY").box(x1-x0,yb-ya,z1-z0,centered=False).translate((x0,ya,z0))
# cable notch through lip and lip hinge
card = card.cut(box(-1,LIP+HW_LIP,(W-NOTCH_W)/2,(W+NOTCH_W)/2,-1,T+1))
# foot notches in rails at Q
nx0,nx1 = xQ-3.5, xQ+1.5
card = card.cut(box(nx0,nx1,y0-EAR_W-K-0.3,y0-K+0.01,-1,T+1))
card = card.cut(box(nx0,nx1,y1+K-0.01,y1+EAR_W+K+0.3,-1,T+1))
# living hinges: grooves from the top, skin left on the bed
card = card.cut(box(LIP,LIP+HW_LIP,-1,W+1,SKIN,T+1))
card = card.cut(box(XP0,XP0+HW,y0,y1,SKIN,T+1))
card = card.cut(box(xA1,xA1+HW,y0,y1,SKIN,T+1))
cq.exporters.export(card,"wallet_stand.step")
cq.exporters.export(card,"wallet_stand.stl",tolerance=0.01,angularTolerance=0.1)
v = card.val().Volume()
print(f"volume {v/1000:.2f} cm3, PETG ~{v/1000*1.27:.1f} g, valid={card.val().isValid()}")
import json; json.dump(dict(xPc=xPc,xA1=xA1,xE=xE,B=B,C=C,xQ=xQ,Qang=Qang,nx0=nx0,nx1=nx1),open("geo.json","w"))
