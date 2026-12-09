"""Festival of Lights & Colors parade float seated at z=0: wheeled painted_metal (#f58a14) float carrying a giant lotus lamp centerpiece surrounded by gulal-powder fountains."""
import sand3d as s3d

ORANGE = ("painted_metal", "#F58A14")
GOLD = ("brass", "#E8C14A")
CRIMSON = ("painted_metal", "#C9243B")
TEAL = ("painted_metal", "#1F8A8C")
GLOW = ("light", "#FFD24C")
WHEEL = ("rubber", "#1E2024")


def build():
    parts = []
    # Four rubber wheels at z=0
    with s3d.facets(8):
        for wx in (-1050, 1050):
            for wy in (-520, 520):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 320, 90), *WHEEL), x=wx, y=wy, z=160, rx=90))

    # Main orange float deck at z=320..620
    parts.append(s3d.at(s3d.material(s3d.box("float_deck", 2800, 1250, 300), *ORANGE), z=320))
    parts.append(s3d.at(s3d.material(s3d.box("deck_trim_front", 2800, 40, 80), *GOLD), y=-625, z=540))
    parts.append(s3d.at(s3d.material(s3d.box("deck_trim_back", 2800, 40, 80), *GOLD), y=625, z=540))

    # Central lotus lamp pedestal + glowing diya bowl + flame
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lotus_pedestal", 420, 480), *CRIMSON), z=620))
        parts.append(s3d.at(s3d.material(s3d.cone("diya_bowl", 320, 220, d2=560), *GOLD), z=1100))
        parts.append(s3d.at(s3d.material(s3d.cone("diya_flame", 140, 320, d2=20), *GLOW), z=1320))

        # 4 lotus petal shells around the diya bowl
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cone(f"lotus_petal_{i}", 220, 360, d2=40), *CRIMSON), x=0, y=340, z=1080, rx=-35, rz=i * 90))

    # 4 gulal-powder fountain spires at corners
    for i, (fx, fy) in enumerate(((-1050, -420), (1050, -420), (-1050, 420), (1050, 420))):
        with s3d.facets(6):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"gulal_spire_{i}", 160, 640), *TEAL), x=fx, y=fy, z=620))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"gulal_burst_{i}", 240), *GLOW), x=fx, y=fy, z=1260))

    return s3d.assembly("wf_holi_diwali_parade_float", *parts)
