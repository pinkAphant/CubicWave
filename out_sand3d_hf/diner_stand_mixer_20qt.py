"""Commercial 20-quart planetary bakery dough mixer with bowl and hinged safety guard."""
import sand3d as s3d

GREY_CAST = ("painted_metal", "#7A828A")
BRUSHED = ("brushed_steel", "#D0D6DC")
CHROME = ("chrome", "#D8DFE6")
BLACK_KNOB = ("rubber", "#1E2024")

W, D, H = 480, 560, 840


def build():
    parts = []
    # Heavy industrial grey pedestal base (460 x 540 x 72 at z=0..72)
    base = s3d.at(s3d.material(s3d.box("mixer_pedestal_base", 480, 554, 72), *GREY_CAST), x=0, y=0, z=0)
    column = s3d.at(s3d.material(s3d.box("mixer_vertical_column", 190, 220, 580), *GREY_CAST), x=0, y=150, z=72)
    gearbox = s3d.at(s3d.material(s3d.box("mixer_gearbox_head", 280, 480, 188), *GREY_CAST), x=0, y=20, z=652)
    parts.extend([base, column, gearbox])

    # Side gear-shift lever & bowl-lift handwheel
    with s3d.facets(8):
        handwheel_axle = s3d.at(
            s3d.material(s3d.cylinder("handwheel_axle", 24, 76), *CHROME),
            x=90, y=150, z=420, ry=90,
        )
        handwheel = s3d.at(
            s3d.material(s3d.cylinder("bowl_lift_handwheel", 130, 24), *BLACK_KNOB),
            x=156, y=150, z=420, ry=90,
        )
        gear_lever = s3d.at(
            s3d.material(s3d.cylinder("gear_shift_lever", 18, 110), *CHROME),
            x=-136, y=80, z=730, ry=-55,
        )
        shaft_hub = s3d.at(
            s3d.material(s3d.cylinder("planetary_shaft_hub", 110, 72), *GREY_CAST),
            x=0, y=-110, z=584,
        )
        parts.extend([handwheel_axle, handwheel, gear_lever, shaft_hub])

    # Twin bowl cradle arms + deep brushed_steel mixing bowl (d=340, h=290 mm, facets(14))
    for side, ax in (("left", -180), ("right", 180)):
        arm = s3d.at(s3d.material(s3d.box(f"bowl_cradle_arm_{side}", 42, 260, 48), *GREY_CAST), x=ax, y=-40, z=320)
        parts.append(arm)

    with s3d.facets(14):
        bowl_outer = s3d.at(
            s3d.material(s3d.cylinder("mixing_bowl_body", 340, 290), *BRUSHED),
            x=0, y=-110, z=240,
        )
        bowl_cav = s3d.at(s3d.cylinder("mixing_bowl_cavity", 312, 270), x=0, y=-110, z=264)
        bowl = s3d.cut(bowl_outer, bowl_cav)
        parts.append(bowl)

    # Front curved chrome safety-wire bowl guard hinged via `bowl_guard_hinge` (axis='Z', range=(0, 110))
    guard_top = s3d.at(s3d.material(s3d.box("guard_upper_bar", 360, 14, 14), *CHROME), x=0, y=-276, z=554)
    guard_mid = s3d.at(s3d.material(s3d.box("guard_mid_bar", 360, 14, 14), *CHROME), x=0, y=-276, z=508)
    guard_l = s3d.at(s3d.material(s3d.box("guard_left_strut", 14, 150, 72), *CHROME), x=-174, y=-204, z=504)
    guard_r = s3d.at(s3d.material(s3d.box("guard_right_strut", 14, 150, 72), *CHROME), x=174, y=-204, z=504)
    guard_group = s3d.group("bowl_guard_group", guard_top, guard_mid, guard_l, guard_r)

    guard_joint = s3d.joint(
        "bowl_guard_hinge",
        guard_group,
        on=s3d.bbox(shaft_hub, "+X"),
        kind="revolute",
        axis="Z",
        range=(0, 110),
    )
    parts.append(guard_joint)

    return s3d.assembly("diner_stand_mixer_20qt", *parts)
