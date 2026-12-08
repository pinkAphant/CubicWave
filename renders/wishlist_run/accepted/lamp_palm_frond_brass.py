"""Vice City brass palm-tree floor lamp with sculpted frond canopy."""
import sand3d as s3d

BRASS = ("brass", "#C9A24B")
LEAF = ("painted_metal", "#2E7D4F")
LIGHT = ("light", "#FFE494")


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("lamp_base", 520, 48), *BRASS), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("lamp_stem", 48, 1520), *BRASS), z=48)
        parts.extend([base, stem])

    # 8 sculpted fronds radiating from the crown
    for i in range(8):
        ang = i * 45
        frond = s3d.at(
            s3d.material(s3d.wedge(f"frond_{i}", 220, 60, 260, top=20), *LEAF),
            x=0,
            y=180,
            z=1560,
            rx=25,
            rz=ang,
        )
        parts.append(frond)

    with s3d.facets(8):
        bulb = s3d.at(s3d.material(s3d.sphere("warm_bulb", 140), *LIGHT), z=1500)
        parts.append(bulb)

    return s3d.assembly("lamp_palm_frond_brass", *parts)
