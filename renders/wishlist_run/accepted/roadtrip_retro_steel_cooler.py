"""1960s steel-belted picnic cooler chest with hinged embossed lid."""
import sand3d as s3d

RED = ("painted_metal", "#C82824")
CREAM = ("painted_metal", "#EAE8E0")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Hollowed red steel tub (620 x 380 x 320 at z=0)
    tub_outer = s3d.at(s3d.material(s3d.box("cooler_tub", 620, 380, 320), *RED), z=0)
    tub_cav = s3d.at(s3d.box("cooler_cavity", 580, 340, 300), z=30)
    tub = s3d.cut(tub_outer, tub_cav)
    parts.append(tub)

    # Cream embossed lid on revolute hinge along back top edge (+Y)
    lid_base = s3d.at(s3d.material(s3d.box("cooler_lid", 620, 380, 48), *CREAM), z=320)
    lid_emboss = s3d.at(s3d.material(s3d.box("lid_emboss_rim", 560, 320, 16), *CREAM), z=368)
    lid_grp = s3d.group("cooler_lid_group", lid_base, lid_emboss)
    s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(tub, "+Y+Z"), kind="revolute", axis="X", range=(0, 95))
    parts.append(lid_grp)

    # Chrome side handles (flush with 620 mm width)
    with s3d.facets(8):
        for side, hx in [("left", -302), ("right", 302)]:
            handle = s3d.at(s3d.material(s3d.box(f"side_handle_{side}", 16, 140, 24), *CHROME), x=hx, z=220)
            parts.append(handle)

        # Front bottle opener
        opener = s3d.at(s3d.material(s3d.cylinder("bottle_opener", 24, 16), *CHROME), x=220, y=-182, z=240, rx=90)
        parts.append(opener)

    return s3d.assembly("roadtrip_retro_steel_cooler", *parts)
