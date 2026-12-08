"""Single-cutaway sunburst electric guitar on folding tripod stand (350x280x1010mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#6E351B")
CHROME = ("chrome", "#DCE2E8")
BRASS = ("brass", "#D9AC3C")
OAK = ("oak", "#5A3820")
STEEL = ("steel", "#23262C")


def build():
    parts = []
    # Folding tripod base seated at z=0
    with s3d.facets(8):
        for i, (lx, ly) in enumerate([(-140, -110), (140, -110), (0, 140)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 18, 220), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_hub", 48, 60), *STEEL), z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_post", 24, 120), *STEEL), z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_cradle", 120, 24), *STEEL), z=360))

    # Arched guitar body (z=380..820)
    parts.append(s3d.at(s3d.material(s3d.box("guitar_body", 340, 48, 440), *WALNUT), z=380))
    parts.append(s3d.at(s3d.material(s3d.box("guitar_arch", 300, 68, 400), *WALNUT), z=400))
    parts.append(s3d.at(s3d.material(s3d.box("cutaway", 90, 56, 120), *WALNUT), x=-120, z=700))

    # Twin chrome humbuckers + 4 brass knobs
    for i, pz in enumerate([520, 620]):
        parts.append(s3d.at(s3d.material(s3d.box(f"humbucker_{i}", 76, 16, 44), *CHROME), y=-36, z=pz))
    with s3d.facets(8):
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"knob_{i}", 22, 16), *BRASS), x=90, y=-36, z=420 + i * 48, rx=90))

    # Oak set neck + headstock (z=820..1010)
    parts.append(s3d.at(s3d.material(s3d.box("set_neck", 56, 28, 190), *OAK), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("headstock", 140, 24, 110), *OAK), z=900))
    return s3d.assembly("hobby_electric_guitar_lespaul_stand", *parts)
