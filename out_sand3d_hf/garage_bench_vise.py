"""Heavy cast mechanic swivel bench vise with sliding front jaw and T-bar leadscrew."""
import sand3d as s3d

BLUE_CAST = ("painted_metal", "#2A5684")
STEEL = ("brushed_steel", "#C0C6CE")
CHROME = ("chrome", "#D4D9DF")

W, D, H = 200, 420, 220


def build():
    parts = []
    # Circular swivel base flange at z=0 .. 26 (d=200)
    with s3d.facets(12):
        swivel_base = s3d.at(s3d.material(s3d.cylinder("swivel_base_flange", 200, 26), *BLUE_CAST), x=0, y=50, z=0)
        parts.append(swivel_base)

    # Rear fixed jaw body (z=26..216) + flat brushed_steel anvil horn + serrated steel jaw plate
    fixed_body = s3d.at(s3d.material(s3d.box("fixed_jaw_body", 136, 170, 140), *BLUE_CAST), x=0, y=55, z=26)
    fixed_tower = s3d.at(s3d.material(s3d.box("fixed_jaw_tower", 136, 76, 54), *BLUE_CAST), x=0, y=8, z=166)
    anvil_horn = s3d.at(s3d.material(s3d.box("rear_anvil_horn", 118, 114, 22), *STEEL), x=0, y=130, z=166)
    fixed_plate = s3d.at(s3d.material(s3d.box("fixed_serrated_jaw", 132, 16, 46), *STEEL), x=0, y=-34, z=174)
    guide_rail = s3d.at(s3d.material(s3d.box("slide_guide_channel", 64, 210, 48), *STEEL), x=0, y=-45, z=56)
    parts.extend([fixed_body, fixed_tower, anvil_horn, fixed_plate, guide_rail])

    # Mating sliding front jaw + chrome T-bar leadscrew handle on prismatic joint `vise_jaw_slide`
    slide_bar = s3d.at(s3d.material(s3d.box("sliding_jaw_beam", 54, 190, 40), *BLUE_CAST), x=0, y=-80, z=60)
    front_tower = s3d.at(s3d.material(s3d.box("front_jaw_tower", 136, 68, 146), *BLUE_CAST), x=0, y=-136, z=74)
    front_plate = s3d.at(s3d.material(s3d.box("front_serrated_jaw", 132, 16, 46), *STEEL), x=0, y=-96, z=174)
    with s3d.facets(8):
        leadscrew_hub = s3d.at(
            s3d.material(s3d.cylinder("leadscrew_collar", 36, 64), *CHROME),
            x=0, y=-170, z=118, rx=90,
        )
        t_bar = s3d.at(
            s3d.material(s3d.cylinder("leadscrew_t_bar", 16, 196), *CHROME),
            x=-98, y=-226, z=118, ry=90,
        )

    moving_jaw = s3d.group("sliding_jaw_group", slide_bar, front_tower, front_plate, leadscrew_hub, t_bar)

    vise_joint = s3d.joint(
        "vise_jaw_slide",
        moving_jaw,
        on=s3d.bbox(guide_rail, "-Y"),
        kind="prismatic",
        axis="-Y",
        range=(0, 140),
    )
    parts.append(vise_joint)

    return s3d.assembly("garage_bench_vise", *parts)
