"""Iconic heavy painted_metal countertop stand mixer seated at z=0."""
import sand3d as s3d

CORAL = ("painted_metal", "#E86A58")
STEEL = ("brushed_steel", "#CDD2D8")
CHROME = ("chrome", "#DDE2E8")
BLACK = ("plastic", "#25282E")


def build():
    # Contoured oblong base pedestal (230 x 350 x 44 at z=0) + locking turntable ring
    base = s3d.at(s3d.material(s3d.box("mixer_base_pedestal", 230, 350, 44), *CORAL), z=0)
    with s3d.facets(12):
        turntable = s3d.at(s3d.material(s3d.cylinder("turntable_ring", 170, 14), *CHROME), y=-70, z=44)

        # Seated brushed_steel mixing bowl
        bowl_prof = s3d.poly([
            (0, 0),
            (66, 0),
            (95, 136),
            (83, 136),
            (56, 14),
            (0, 14),
        ])
        bowl = s3d.at(s3d.material(s3d.revolve("mixing_bowl", bowl_prof, angle=360), *STEEL), y=-70, z=58)

    bowl_handle = s3d.at(s3d.material(s3d.box("bowl_loop_handle", 24, 46, 68), *STEEL), x=-94, y=-70, z=110)

    # Curved rear neck column (z=44..254)
    neck = s3d.at(s3d.material(s3d.box("rear_neck_column", 130, 100, 210), *CORAL), y=115, z=44)

    # Bullet-shaped motor head + chrome trim band + speed lever + beater shaft on head_tilt_hinge
    head = s3d.at(s3d.material(s3d.box("motor_head", 156, 300, 116), *CORAL), y=10, z=244)
    trim = s3d.at(s3d.material(s3d.box("chrome_trim_band", 164, 290, 24), *CHROME), y=10, z=290)
    lever = s3d.at(s3d.material(s3d.box("speed_lever", 18, 28, 38), *BLACK), x=86, y=30, z=280)
    with s3d.facets(8):
        beater = s3d.at(s3d.material(s3d.cylinder("beater_shaft", 16, 140), *CHROME), y=-70, z=110)

    head_grp = s3d.group("head_tilt_group", head, trim, lever, beater)
    hinge = s3d.joint(
        "head_tilt_hinge",
        head_grp,
        on=s3d.bbox(neck, "+Z"),
        kind="revolute",
        axis="X",
        range=(0, 45),
    )

    return s3d.assembly(
        "kit_stand_mixer",
        base,
        turntable,
        bowl,
        bowl_handle,
        neck,
        hinge,
    )
