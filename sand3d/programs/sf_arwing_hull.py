"""sf_arwing_hull — 4800 x 3600 x 1200 mm faceted swept-wing starfighter.

Dreamcast++ low-poly Arwing, fuselage axis along X: lofted hull (nose tip
x -2400 to tail x +2100), faceted canopy wedge on top (z to 1200), twin wings
swept rz +-30 with dihedral rx +-12 (kept inside the span), axis-aligned
wing-tip pods at y +-1800 carrying red fins, twin 6-gon thruster nozzles
ending exactly at x +2400, and three steel landing skids on the floor z = 0.
"""
import sand3d as s3d

HULL = ("painted_metal", "#E8E4D8")
RED = ("painted_metal", "#D8452E")
GLASS = ("painted_metal", "#6FA8DC")
DARK = ("painted_metal", "#2E3238")
STEEL = ("steel", "#4A4E54")


def build():
    parts = []

    # Fuselage: lofted along X, sections in YZ planes (ry=90), centre z 650.
    nose_tip = s3d.at(s3d.rect(60, 60), x=-2400, ry=90)
    nose = s3d.at(s3d.rect(320, 420), x=-1300, ry=90)
    mid = s3d.at(s3d.rect(560, 820), x=0, ry=90)
    tail = s3d.at(s3d.rect(460, 720), x=2100, ry=90)
    fus = s3d.at(s3d.loft("fuselage", nose_tip, nose, mid, tail), z=650)
    parts.append(s3d.material(fus, *HULL))

    # Faceted canopy: wedge risen along Z, top narrowed along X, top z 1200.
    canopy = s3d.at(s3d.wedge("canopy", 600, 900, 320, 220),
                    x=-350, z=880)
    parts.append(s3d.material(canopy, *GLASS))

    # Twin swept wings (chord 800 X, span 2400 local Y, thickness 100 Z).
    wings = None
    for k, (sy, rz, rx) in enumerate(((1, -30, 12), (-1, 30, -12))):
        wing = s3d.box(f"wing_{k}", 800, 2400, 100)
        wing = s3d.at(wing, x=200, y=500 * sy, z=620, rz=rz, rx=rx * sy)
        wings = wing if wings is None else s3d.join(wings, wing)
    parts.append(s3d.material(wings, *HULL))

    # Wing-tip pods at y +-1800 (exact span) with red vertical fins.
    pods = None
    for k, sy in enumerate((1, -1)):
        pod = s3d.box(f"tip_pod_{k}", 900, 600, 120)
        pod = s3d.at(pod, x=850, y=1500 * sy, z=620)
        pods = pod if pods is None else s3d.join(pods, pod)
    parts.append(s3d.material(pods, *HULL))
    fins = None
    for k, sy in enumerate((1, -1)):
        fin = s3d.box(f"tip_fin_{k}", 500, 120, 460)
        fin = s3d.at(fin, x=850, y=1500 * sy, z=680)
        fins = fin if fins is None else s3d.join(fins, fin)
    parts.append(s3d.material(fins, *RED))

    # Twin rear thruster nozzles ending exactly at x +2400.
    nozzle_parts = []
    for k, sy in enumerate((1, -1)):
        ring = s3d.extrude(f"thruster_{k}", s3d.polygon(6, 520), 400)
        ring = s3d.at(ring, ry=90, x=2000, y=320 * sy, z=650)
        ring = s3d.material(ring, *STEEL)
        core = s3d.extrude(f"thruster_core_{k}", s3d.polygon(6, 360), 420)
        core = s3d.at(core, ry=90, x=1980, y=320 * sy, z=650)
        core = s3d.material(core, *DARK)
        nozzle_parts.extend((ring, core))
    parts.append(s3d.group("thrusters", *nozzle_parts))

    # Landing skids: three pads on the floor with legs up into the body.
    skids = None
    for k, (sx, sy) in enumerate(((-1200, 0), (600, 700), (600, -700))):
        pad = s3d.box(f"skid_pad_{k}", 900, 220, 100)
        pad = s3d.at(pad, x=sx, y=sy, z=0)
        leg = s3d.box(f"skid_leg_{k}", 120, 120, 420)
        leg = s3d.at(leg, x=sx, y=sy, z=100)
        unit = s3d.join(pad, leg)
        skids = unit if skids is None else s3d.join(skids, unit)
    parts.append(s3d.material(skids, *STEEL))

    return s3d.assembly("sf_arwing_hull", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/sf_arwing_hull.glb")
