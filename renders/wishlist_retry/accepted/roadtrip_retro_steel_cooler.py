"""1960s steel-belted picnic cooler chest with hinged lid."""
import sand3d as s3d

RED = ("painted_metal", "#C82824")
CREAM = ("painted_metal", "#EAE8E0")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # 620 x 380 x 440 mm steel-belted picnic cooler chest seated at z=0
    tub = s3d.at(s3d.material(s3d.box("cooler_tub", 620, 380, 360), *RED), z=0)
    tub_cav = s3d.at(s3d.box("cooler_tub_cav", 580, 340, 320), z=40)
    tub = s3d.cut(tub, tub_cav)
    parts.append(tub)

    # Embossed cream lid
    lid = s3d.at(s3d.material(s3d.box("cooler_lid", 620, 380, 60), *CREAM), z=360)
    lid_emb = s3d.at(s3d.material(s3d.box("lid_emboss", 540, 300, 20), *CREAM), z=420)
    lid_grp = s3d.group("cooler_lid_group", lid, lid_emb)
    s3d.joint(
        "lid_hinge",
        lid_grp,
        on=s3d.bbox(tub, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 95),
    )
    parts.append(lid_grp)

    # Chrome side handles
    for side, sx in [("left", -320), ("right", 320)]:
        handle = s3d.at(
            s3d.material(s3d.box(f"side_handle_{side}", 20, 140, 24), *CHROME),
            x=sx,
            z=220,
        )
        parts.append(handle)

    # Front bottle opener
    opener = s3d.at(
        s3d.material(s3d.box("bottle_opener", 24, 16, 48), *CHROME),
        x=220,
        y=-194,
        z=280,
    )
    parts.append(opener)

    return s3d.assembly("roadtrip_retro_steel_cooler", *parts)
