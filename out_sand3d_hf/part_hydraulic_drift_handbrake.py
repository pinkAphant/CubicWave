"""120x340x420 mm vertical hydraulic drift handbrake lever seated at z=0."""
import sand3d as s3d

WIDTH = 120
DEPTH = 340
HEIGHT = 420

STEEL = ("steel", "#2C3034")
BLUE_ALU = ("painted_metal", "#2E5896")
CHROME = ("chrome", "#CFD6DC")
FOAM = ("foam", "#24262A")
BRASS = ("brass", "#C9A248")


def build():
    parts = []
    # Heavy steel mounting baseplate seated at z=0
    base_plate = s3d.at(s3d.material(s3d.chamfer(s3d.box("handbrake_base_plate", WIDTH, DEPTH, 24), 6), *STEEL), z=0)
    parts.append(base_plate)

    # Twin vertical clevis bracket plates
    for i, sx in enumerate((-1, 1)):
        clevis = s3d.at(
            s3d.material(s3d.chamfer(s3d.box("clevis_bracket_%d" % i, 16, 120, 110), 6), *STEEL),
            x=sx * 24,
            y=-50,
            z=24,
        )
        parts.append(clevis)

    # Master cylinder body + reservoir cap mounted behind clevis
    with s3d.facets(10):
        mc_body = s3d.at(s3d.material(s3d.cylinder("master_cylinder_body", 44, 150), *STEEL), y=18, z=56, rx=-90)
        mc_mount = s3d.at(s3d.material(s3d.box("master_cyl_mount", 44, 80, 34), *STEEL), y=90, z=24)
        mc_res = s3d.at(s3d.material(s3d.cylinder("fluid_reservoir", 48, 82), *CHROME), y=105, z=74)
        mc_cap = s3d.at(s3d.material(s3d.cylinder("reservoir_cap", 52, 16), *BRASS), y=105, z=156)
        pushrod = s3d.at(s3d.material(s3d.cylinder("actuator_pushrod", 14, 70), *CHROME), y=-52, z=71, rx=-90)
        parts.extend([mc_body, mc_mount, mc_res, mc_cap, pushrod])

    # Articulated anodized lever arm + foam grip
    lever_arm = s3d.at(s3d.material(s3d.chamfer(s3d.box("anodized_lever_arm", 22, 34, 200), 4), *BLUE_ALU), y=-50, z=90)
    with s3d.facets(10):
        grip = s3d.at(s3d.material(s3d.cylinder("foam_hand_grip", 36, 130), *FOAM), y=-50, z=290)
    lever_grp = s3d.group("handbrake_lever_group", lever_arm, grip)
    s3d.joint(
        "lever_pull",
        lever_grp,
        on=s3d.bbox(base_plate, "+Z"),
        kind="revolute",
        axis="X",
        range=(0, 32),
    )
    parts.append(lever_grp)

    return s3d.assembly("part_hydraulic_drift_handbrake", *parts)
