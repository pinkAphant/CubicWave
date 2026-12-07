"""Red foot-pedal hospital biohazard waste bin seated at z=0 (400x380x620mm)."""
import sand3d as s3d

CRIMSON = ("glossy_plastic", "#C82424")
STEEL = ("brushed_steel", "#C4CCD2")
BLACK = ("plastic", "#1E2024")


def build():
    # Tapered crimson hollowed waste tub (z=0..540)
    bot_sec = s3d.at(s3d.rect(340, 320, r=16), x=0, y=0, z=0)
    top_sec = s3d.at(s3d.rect(400, 360, r=18), x=0, y=0, z=540)
    with s3d.facets(8):
        tub_outer = s3d.loft("bio_tub_outer", bot_sec, top_sec)
    tub_cut = s3d.at(s3d.box("bio_tub_cut", 320, 290, 520), x=0, y=0, z=24)
    tub = s3d.at(s3d.material(s3d.cut(tub_outer, tub_cut), *CRIMSON), x=0, y=0, z=0)

    # Protruding front brushed_steel foot treadle pedal
    pedal = s3d.at(s3d.material(s3d.box("foot_treadle_pedal", 140, 56, 18), *STEEL), x=0, y=-172, z=10)

    # Black biohazard emblem plaque on front wall
    plaque = s3d.at(s3d.material(s3d.box("biohazard_plaque", 120, 14, 120), *BLACK), x=0, y=-174, z=280)

    # Fitted red dome-beveled lid hinged along rear edge (+Y)
    lid_base = s3d.at(s3d.material(s3d.chamfer(s3d.box("bio_lid_rim", 400, 360, 44), 8), *CRIMSON), x=0, y=0, z=540)
    lid_dome = s3d.at(s3d.material(s3d.chamfer(s3d.box("bio_lid_dome", 320, 280, 40), 12), *CRIMSON), x=0, y=0, z=580)
    lid_grp = s3d.group("bio_lid_group", lid_base, lid_dome)
    s3d.joint(
        "bio_lid_hinge",
        lid_grp,
        on=s3d.bbox(tub, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 85),
    )

    return s3d.assembly("clinic_biohazard_bin", tub, pedal, plaque, lid_grp)
