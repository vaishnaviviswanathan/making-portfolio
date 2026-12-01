# Wallet Card Stand - Fusion 360 script
# Run: Utilities > Add-Ins > Scripts and Add-Ins > Scripts tab > "+" > pick this folder > Run.
# Change the numbers below, re-run, and a new design is built. Units are mm.
import adsk.core, adsk.fusion, traceback, math

L, W        = 85.0, 54.0    # card footprint
R           = 3.0           # corner radius
T_EXPR      = '2 mm'        # card thickness (user parameter "thickness")
SKIN_EXPR   = '0.5 mm'      # living hinge skin left on the bed ("skin")
HW, HW_LIP  = 2.5, 3.5      # hinge groove widths
K           = 0.6           # cut gap around the folding flap
LIP         = 7.0           # front lip length
NOTCH_W     = 16.0          # cable notch in the lip
RAIL        = 10.6          # flap starts this far in from each long edge
XP0         = 21.0          # backrest hinge starts here (from front edge)
A           = 22.0          # backrest length, hinge centre to hinge centre
EAR_W, EAR_L= 6.6, 3.0      # locking ears on the brace foot
REAR        = 2.5           # solid bar at the back edge
THETA       = 63.0          # viewing angle of the backrest

def run(context):
    ui = None
    try:
        app = adsk.core.Application.get(); ui = app.userInterface
        app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        design = adsk.fusion.Design.cast(app.activeProduct)
        design.designType = adsk.fusion.DesignTypes.ParametricDesignType
        root = design.rootComponent
        VI = adsk.core.ValueInput
        up = design.userParameters
        up.add('thickness', VI.createByString(T_EXPR), 'mm', 'card thickness')
        up.add('skin', VI.createByString(SKIN_EXPR), 'mm', 'living hinge skin')

        # derived geometry: where the brace foot lands so the backrest sits at THETA
        xPc = XP0 + HW/2
        xA1 = xPc + A - HW/2
        xE  = L - REAR - K
        B   = xE - (xA1 + HW/2)
        c   = math.cos(math.radians(THETA))
        C   = (2*A*c + math.sqrt((2*A*c)**2 - 4*(A*A - B*B))) / 2
        xQ  = xPc + C
        y0, y1 = RAIL, W - RAIL

        def p(x, y): return adsk.core.Point3D.create(x/10.0, y/10.0, 0)
        ext = root.features.extrudeFeatures

        def poly(plane, pts, name):
            sk = root.sketches.add(plane); sk.name = name
            ln = sk.sketchCurves.sketchLines
            first = prev = ln.addByTwoPoints(p(*pts[0]), p(*pts[1]))
            for q in pts[2:]:
                prev = ln.addByTwoPoints(prev.endSketchPoint, p(*q))
            ln.addByTwoPoints(prev.endSketchPoint, first.startSketchPoint)
            return sk

        def rect(plane, x0, y0_, x1, y1_, name):
            return poly(plane, [(x0,y0_),(x1,y0_),(x1,y1_),(x0,y1_)], name)

        def extrude(sk, dist, op, name):
            prof = adsk.core.ObjectCollection.create()
            for pr in sk.profiles: prof.add(pr)
            inp = ext.createInput(prof, op)
            inp.setDistanceExtent(False, VI.createByString(dist))
            f = ext.add(inp); f.name = name; return f

        NEW = adsk.fusion.FeatureOperations.NewBodyFeatureOperation
        CUT = adsk.fusion.FeatureOperations.CutFeatureOperation
        xy = root.xYConstructionPlane

        # 1 card blank
        f = extrude(rect(xy, 0, 0, L, W, 'Card outline'), 'thickness', NEW, 'Card')
        body = f.bodies.item(0); body.name = 'Wallet stand'
        edges = adsk.core.ObjectCollection.create()
        for e in body.edges:
            s, t = e.startVertex.geometry, e.endVertex.geometry
            if abs(s.x-t.x) < 1e-6 and abs(s.y-t.y) < 1e-6: edges.add(e)
        fi = root.features.filletFeatures.createInput()
        try:
            fi.edgeSetInputs.addConstantRadiusEdgeSet(edges, VI.createByReal(R/10.0), True)
        except Exception:
            fi.addConstantRadiusEdgeSet(edges, VI.createByReal(R/10.0), True)
        root.features.filletFeatures.add(fi).name = 'Card corners'

        # 2 U-shaped gap that frees the folding flap (backrest + brace + ears)
        u = [(XP0,y0-K),(xE-EAR_L-K,y0-K),(xE-EAR_L-K,y0-EAR_W-K),(xE+K,y0-EAR_W-K),
             (xE+K,y1+EAR_W+K),(xE-EAR_L-K,y1+EAR_W+K),(xE-EAR_L-K,y1+K),(XP0,y1+K),
             (XP0,y1),(xE-EAR_L,y1),(xE-EAR_L,y1+EAR_W),(xE,y1+EAR_W),(xE,y0-EAR_W),
             (xE-EAR_L,y0-EAR_W),(xE-EAR_L,y0),(XP0,y0)]
        extrude(poly(xy, u, 'Flap cut'), 'thickness', CUT, 'Free the flap')

        # 3 cable notch through the lip
        extrude(rect(xy, -1, (W-NOTCH_W)/2, LIP+HW_LIP, (W+NOTCH_W)/2, 'Cable notch'),
                'thickness', CUT, 'Cable notch')

        # 4 foot notches in the rails, where the brace ears lock
        nx0, nx1 = xQ-3.5, xQ+1.5
        extrude(rect(xy, nx0, y0-EAR_W-K-0.3, nx1, y0-K+0.01, 'Foot notch L'), 'thickness', CUT, 'Foot notch L')
        extrude(rect(xy, nx0, y1+K-0.01, nx1, y1+EAR_W+K+0.3, 'Foot notch R'), 'thickness', CUT, 'Foot notch R')

        # 5 living hinges: grooves cut from the top, thin skin left on the bed
        pi = root.constructionPlanes.createInput()
        pi.setByOffset(xy, VI.createByString('skin'))
        hp = root.constructionPlanes.add(pi); hp.name = 'Hinge skin plane'
        extrude(rect(hp, LIP, -1, LIP+HW_LIP, W+1, 'Lip hinge'), 'thickness', CUT, 'Lip hinge')
        extrude(rect(hp, XP0, y0, XP0+HW, y1, 'Backrest hinge'), 'thickness', CUT, 'Backrest hinge')
        extrude(rect(hp, xA1, y0, xA1+HW, y1, 'Apex hinge'), 'thickness', CUT, 'Apex hinge')

        ui.messageBox('Wallet stand built.\nBackrest %.0f mm at %.0f deg, brace %.1f mm, foot lands %.1f mm behind the backrest hinge.\n'
                      'Export: right-click the body > Save As Mesh (STL).' % (A, THETA, B, C))
    except Exception:
        if ui: ui.messageBox('Failed:\n{}'.format(traceback.format_exc()))
