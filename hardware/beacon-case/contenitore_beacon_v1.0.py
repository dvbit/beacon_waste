"""Contenitore stagno per beacon Holyiot 22049 - v1.0 (Autodesk Fusion API).

Crea un documento NUOVO con tutte le quote come User Parameters (Modifica > Cambia parametri).
Specifica: README.md, punti R1..R8. Unita' delle espressioni: mm. Asse Z verso l'alto, Z=0 = piano biadesivo.

Impilamento:  BASE (ASA) -> beacon -> MEMBRANA (TPU 95A) -> COPERCHIO (ASA) -> 4 viti M3x8
"""
import adsk.core
import adsk.fusion

# nome: (espressione, descrizione)
PARAMS = [
    # --- R1: beacon, dal manuale Holyiot 22049 (diametro 32, spessore 10) ---
    ("beacon_d", "32 mm", "Diametro beacon"),
    ("beacon_h", "10 mm", "Spessore beacon"),
    ("gioco", "0.3 mm", "Gioco radiale sede beacon"),
    # --- R2: base e flangia per il biadesivo ---
    ("fondo", "2.4 mm", "Spessore fondo e flangia"),
    ("lato", "52 mm", "Lato corpo"),
    ("raggio", "8.5 mm", "Raggio angoli corpo"),
    ("flangia_lato", "64 mm", "Lato flangia biadesivo"),
    ("flangia_raggio", "12 mm", "Raggio angoli flangia"),
    ("raccordo", "4 mm", "Raccordo corpo-flangia, devia gli urti"),
    ("z_bordo", "fondo + beacon_h", "Quota battuta base-coperchio"),
    # --- R3: membrana TPU = guarnizione + pulsante in un pezzo solo ---
    ("tpu_d", "46.6 mm", "Diametro membrana"),
    ("tpu_s", "1.6 mm", "Spessore piastra TPU"),
    ("tpu_flex", "0.8 mm", "Spessore zona flessibile"),
    ("flex_d", "22 mm", "Diametro zona flessibile"),
    ("nocciolo_d", "10 mm", "Diametro nocciolo che preme il pulsante"),
    ("nocciolo_h", "2 mm", "Altezza nocciolo dalla faccia superiore"),
    ("cordone_d", "42 mm", "Diametro medio cordone di tenuta"),
    ("cordone_w", "1.2 mm", "Larghezza cordoni"),
    ("cordone_h", "0.6 mm", "Altezza cordone di tenuta"),
    ("schiaccio", "0.3 mm", "Compressione cordone di tenuta"),
    ("fermo_d", "26 mm", "Diametro medio cordone che blocca il beacon"),
    ("fermo_h", "0.8 mm", "Altezza cordone che blocca il beacon"),
    # --- R4: coperchio ---
    ("sede_d", "47.4 mm", "Diametro sede membrana nel coperchio"),
    ("sede_h", "tpu_s + cordone_h - schiaccio", "Profondita sede: definisce la compressione"),
    ("tetto", "3 mm", "Spessore coperchio sopra la membrana"),
    ("sfogo_d", "35 mm", "Diametro sfogo: la membrana flette e recupera le tolleranze"),
    ("sfogo_h", "0.8 mm", "Profondita sfogo"),
    ("foro_dito", "19 mm", "Foro di accesso al pulsante"),
    ("smusso", "1.5 mm", "Smusso bordo superiore"),
    # --- R5: viti M3x8 fuori dalla tenuta, inserti a caldo in fori ciechi ---
    ("viti_xy", "19.8 mm", "Semi-interasse viti"),
    ("inserto_d", "4 mm", "Foro inserto M3"),
    ("inserto_h", "8 mm", "Profondita foro inserto, cieco"),
    ("vite_d", "3.4 mm", "Foro passante M3"),
    ("testa_d", "6.2 mm", "Lamatura testa M3 cilindrica"),
    ("testa_h", "3 mm", "Profondita lamatura"),
    # --- R6: nome inciso ---
    ("testo_prof", "0.6 mm", "Profondita incisione"),
]
NOMI = ["UMIDO", "PLASTICA", "METVET", "SECCO", "CARTA"]

OP = adsk.fusion.FeatureOperations
VI = adsk.core.ValueInput


def cm(design, nome):
    """Valore del parametro in cm, l'unita' interna di Fusion."""
    return design.userParameters.itemByName(nome).value


def cerchio(design, sk, diam, x=0.0, y=0.0):
    """Cerchio con diametro legato all'espressione. x e y in cm."""
    c = sk.sketchCurves.sketchCircles.addByCenterRadius(
        adsk.core.Point3D.create(x, y, 0), design.unitsManager.evaluateExpression(diam, "mm") / 2)
    if x == 0 and y == 0:
        sk.geometricConstraints.addCoincident(c.centerSketchPoint, sk.originPoint)
    d = sk.sketchDimensions.addDiameterDimension(c, adsk.core.Point3D.create(x + 1, y + 1, 0))
    d.parameter.expression = diam
    return c


def quota_centro(sk, pt, ex, ey):
    """Quota la posizione di un punto rispetto all'origine."""
    ori = adsk.fusion.DimensionOrientations
    for orient, e in ((ori.HorizontalDimensionOrientation, ex), (ori.VerticalDimensionOrientation, ey)):
        if e is None:
            if orient == ori.HorizontalDimensionOrientation:
                sk.geometricConstraints.addVerticalPoints(sk.originPoint, pt)
            continue
        d = sk.sketchDimensions.addDistanceDimension(sk.originPoint, pt, orient, adsk.core.Point3D.create(3, 3, 0))
        d.parameter.expression = e


def estrudi(comp, prof, da, altezza, op, corpo=None):
    """Estrusione tra due quote Z, entrambe come espressioni."""
    ext = comp.features.extrudeFeatures
    inp = ext.createInput(prof, op)
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(VI.createByString(da))
    inp.setDistanceExtent(False, VI.createByString(altezza))
    if corpo:
        inp.participantBodies = [corpo]
    return ext.add(inp)


def disco(design, comp, diam, da, altezza, op, corpo=None):
    sk = comp.sketches.add(comp.xYConstructionPlane)
    cerchio(design, sk, diam)
    return estrudi(comp, sk.profiles.item(0), da, altezza, op, corpo)


def anello(design, comp, medio, larghezza, da, altezza, op, corpo=None):
    sk = comp.sketches.add(comp.xYConstructionPlane)
    cerchio(design, sk, f"{medio} + {larghezza}")
    cerchio(design, sk, f"{medio} - {larghezza}")
    prof = next(p for p in sk.profiles if p.profileLoops.count == 2)
    return estrudi(comp, prof, da, altezza, op, corpo)


def quadrato(design, comp, lato, raggio, da, altezza, op):
    """Prisma quadrato centrato, con spigoli verticali raccordati."""
    sk = comp.sketches.add(comp.xYConstructionPlane)
    h = cm(design, lato) / 2
    P = adsk.core.Point3D.create
    r = sk.sketchCurves.sketchLines.addTwoPointRectangle(P(-h, -h, 0), P(h, h, 0))
    dim, ori = sk.sketchDimensions, adsk.fusion.DimensionOrientations
    a, b = r.item(0), r.item(1)
    dim.addDistanceDimension(a.startSketchPoint, a.endSketchPoint, ori.HorizontalDimensionOrientation,
                             P(0, -h - 1, 0)).parameter.expression = lato
    dim.addDistanceDimension(b.startSketchPoint, b.endSketchPoint, ori.VerticalDimensionOrientation,
                             P(h + 1, 0, 0)).parameter.expression = lato
    quota_centro(sk, r.item(0).startSketchPoint, f"{lato} / 2", f"{lato} / 2")
    f = estrudi(comp, sk.profiles.item(0), da, altezza, op)
    verticali = adsk.core.ObjectCollection.create()
    visti = set()
    for face in f.sideFaces:
        for e in face.edges:
            s, t = e.startVertex.geometry, e.endVertex.geometry
            if abs(s.x - t.x) < 1e-5 and abs(s.y - t.y) < 1e-5 and e.tempId not in visti:
                visti.add(e.tempId)
                verticali.add(e)
    fi = comp.features.filletFeatures
    inp = fi.createInput()
    inp.addConstantRadiusEdgeSet(verticali, VI.createByString(raggio), True)
    fi.add(inp)
    return f


def quattro_fori(design, comp, diam, da, altezza, corpo):
    """R5: un foro quotato sulla diagonale, ripetuto con serie circolare x4."""
    sk = comp.sketches.add(comp.xYConstructionPlane)
    v = cm(design, "viti_xy")
    c = cerchio(design, sk, diam, v, v)
    quota_centro(sk, c.centerSketchPoint, "viti_xy", "viti_xy")
    f = estrudi(comp, sk.profiles.item(0), da, altezza, OP.CutFeatureOperation, corpo)
    ents = adsk.core.ObjectCollection.create()
    ents.add(f)
    cp = comp.features.circularPatternFeatures
    inp = cp.createInput(ents, comp.zConstructionAxis)
    inp.quantity = VI.createByString("4")
    cp.add(inp)


def bordi(corpo, z, d_min, d_max):
    """Primo spigolo alla quota z (cm) con max(|x|, |y|) compreso nell'intervallo (cm)."""
    out = adsk.core.ObjectCollection.create()
    for e in corpo.edges:
        bb = e.boundingBox
        if abs(bb.minPoint.z - z) < 1e-4 and abs(bb.maxPoint.z - z) < 1e-4:
            p = e.pointOnEdge
            if d_min <= max(abs(p.x), abs(p.y)) <= d_max:
                out.add(e)
                return out
    raise RuntimeError(f"Nessuno spigolo a z={z * 10:.2f} mm")


def smussa(comp, edges, dist):
    ch = comp.features.chamferFeatures
    inp = ch.createInput2()
    inp.chamferEdgeSets.addEqualDistanceChamferEdgeSet(edges, VI.createByString(dist), True)
    ch.add(inp)


def nuovo(root, nome, dx=0.0, dy=0.0):
    m = adsk.core.Matrix3D.create()
    m.translation = adsk.core.Vector3D.create(dx, dy, 0)
    occ = root.occurrences.addNewComponent(m)
    occ.component.name = nome
    return occ.component


def crea_base(design, root):
    c = nuovo(root, "Base_ASA")
    f = quadrato(design, c, "flangia_lato", "flangia_raggio", "0 mm", "fondo", OP.NewBodyFeatureOperation)
    b = f.bodies.item(0)
    b.name = "Base"
    quadrato(design, c, "lato", "raggio", "fondo", "beacon_h", OP.JoinFeatureOperation)
    b = c.bRepBodies.item(0)
    z = cm(design, "fondo")
    # Prima lo smusso esterno, poi il raccordo corpo-flangia (R2)
    smussa(c, bordi(b, z, cm(design, "flangia_lato") / 2 - 1e-3, 9), "1 mm")
    fi = c.features.filletFeatures
    inp = fi.createInput()
    inp.addConstantRadiusEdgeSet(bordi(b, z, cm(design, "lato") / 2 - 1e-3, cm(design, "lato") / 2 + 1e-3), VI.createByString("raccordo"), True)
    fi.add(inp)
    # R1: sede del beacon
    disco(design, c, "beacon_d + 2 * gioco", "fondo", "beacon_h", OP.CutFeatureOperation, b)
    # Tacca per estrarre il beacon: resta dentro il cordone di tenuta
    sk = c.sketches.add(c.xYConstructionPlane)
    k = cerchio(design, sk, "8 mm", 0, 1.43)
    quota_centro(sk, k.centerSketchPoint, None, "14.3 mm")
    estrudi(c, sk.profiles.item(0), "z_bordo - 6 mm", "6 mm", OP.CutFeatureOperation, b)
    quattro_fori(design, c, "inserto_d", "z_bordo - inserto_h", "inserto_h", b)


def crea_membrana(design, root):
    """R3: si stampa capovolta, faccia piana sul piatto, senza supporti."""
    c = nuovo(root, "Membrana_TPU")
    f = disco(design, c, "tpu_d", "z_bordo + sede_h - tpu_s", "tpu_s", OP.NewBodyFeatureOperation)
    b = f.bodies.item(0)
    b.name = "Membrana"
    disco(design, c, "flex_d", "z_bordo + sede_h - tpu_s", "tpu_s - tpu_flex", OP.CutFeatureOperation, b)
    disco(design, c, "nocciolo_d", "z_bordo + sede_h - nocciolo_h", "nocciolo_h", OP.JoinFeatureOperation, b)
    anello(design, c, "cordone_d", "cordone_w", "z_bordo + sede_h - tpu_s - cordone_h", "cordone_h",
           OP.JoinFeatureOperation, b)
    anello(design, c, "fermo_d", "cordone_w", "z_bordo + sede_h - tpu_s - fermo_h", "fermo_h",
           OP.JoinFeatureOperation, b)


def crea_coperchio(design, root, nome, dx, dy):
    """R4-R6: si stampa capovolto, faccia incisa sul piatto."""
    c = nuovo(root, f"Coperchio_{nome}", dx, dy)
    f = quadrato(design, c, "lato", "raggio", "z_bordo", "sede_h + tetto", OP.NewBodyFeatureOperation)
    b = f.bodies.item(0)
    b.name = f"Coperchio {nome}"
    top = cm(design, "z_bordo") + cm(design, "sede_h") + cm(design, "tetto")
    smussa(c, bordi(b, top, cm(design, "lato") / 2 - 1e-3, 9), "smusso")
    disco(design, c, "sede_d", "z_bordo", "sede_h", OP.CutFeatureOperation, b)
    disco(design, c, "sfogo_d", "z_bordo + sede_h", "sfogo_h", OP.CutFeatureOperation, b)
    disco(design, c, "foro_dito", "z_bordo", "sede_h + tetto", OP.CutFeatureOperation, b)
    smussa(c, bordi(b, top, 0.6, 1.0), "1 mm")
    quattro_fori(design, c, "vite_d", "z_bordo", "sede_h + tetto", b)
    quattro_fori(design, c, "testa_d", "z_bordo + sede_h + tetto - testa_h", "testa_h", b)
    # R6: nome inciso sulla faccia superiore
    sk = c.sketches.add(c.xYConstructionPlane)
    P = adsk.core.Point3D.create
    ti = sk.sketchTexts.createInput2(nome, 0.45)
    ti.fontName = "Arial"
    ti.textStyle = adsk.fusion.TextStyles.TextStyleBold
    ti.setAsMultiLine(P(-1.6, -2.15, 0), P(1.6, -1.35, 0),
                      adsk.core.HorizontalAlignments.CenterHorizontalAlignment,
                      adsk.core.VerticalAlignments.MiddleVerticalAlignment, 0)
    t = sk.sketchTexts.add(ti)
    estrudi(c, t, "z_bordo + sede_h + tetto - testo_prof", "testo_prof", OP.CutFeatureOperation, b)


def crea_beacon(design, root):
    """Solo ingombro di riferimento: non va stampato."""
    c = nuovo(root, "RIF_Beacon_22049")
    f = disco(design, c, "beacon_d", "fondo", "beacon_h", OP.NewBodyFeatureOperation)
    f.bodies.item(0).name = "Beacon (non stampare)"
    f.bodies.item(0).opacity = 0.5


def run(_context: str):
    app = adsk.core.Application.get()
    app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    design = adsk.fusion.Design.cast(app.activeProduct)
    design.designType = adsk.fusion.DesignTypes.ParametricDesignType
    for nome, espr, nota in PARAMS:
        design.userParameters.add(nome, VI.createByString(espr), "mm", nota)
    root = design.rootComponent
    crea_beacon(design, root)
    crea_base(design, root)
    crea_membrana(design, root)
    # Il primo coperchio e' in posizione montata, gli altri affiancati
    for i, nome in enumerate(NOMI):
        crea_coperchio(design, root, nome, 0 if i == 0 else 7.5 * i, 0)
    for occ in root.occurrences:
        for b in occ.component.bRepBodies:
            bb = b.boundingBox
            print(b.name, "solido" if b.isSolid else "NON SOLIDO", b.lumps.count, round(b.volume, 3), "cm3",
                  [round(10 * (getattr(bb.maxPoint, a) - getattr(bb.minPoint, a)), 2) for a in "xyz"])
    app.activeViewport.fit()
