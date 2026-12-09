"""Stretched chrome chopper motorcycle with raked forks and ape-hangers (840x2480x1180 mm)."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DC")
RED = ("painted_metal", "#B82424")
RUBBER = ("rubber", "#1E2024")
LEATHER = ("leather", "#3A2518")


def build():
    parts = []
    # Fat rear tire + front tire seated at z=0
    with s3d.facets(12):
        r_tire = s3d.at(s3d.material(s3d.tube("rear_fat_tire", 620, 340, 180), *RUBBER),
                        x=-90, y=780, z=310, ry=90)
        f_tire = s3d.at(s3d.material(s3d.tube("front_fat_tire", 660, 360, 140), *RUBBER),
                         x=-70, y=-920, z=330, ry=90)
        parts.extend([r_tire, f_tire])

    # Chrome frame spine + V-twin engine block
    spine = s3d.at(s3d.material(s3d.box("chrome_frame_spine", 64, 1420, 64), *CHROME), y=60, z=340)
    engine = s3d.at(s3d.material(s3d.box("vtwin_engine_block", 260, 340, 280), *CHROME), y=-40, z=320)
    parts.extend([spine, engine])

    # Teardrop fuel tank + leather saddle + sissy bar backrest
    with s3d.facets(8):
        tank = s3d.at(s3d.material(s3d.cone("teardrop_fuel_tank", 240, 420, d2=320), *RED),
                      y=-180, z=560, rx=-90)
        seat = s3d.at(s3d.material(s3d.box("leather_saddle_seat", 280, 380, 90), *LEATHER), y=380, z=520)
        sissy_post = s3d.at(s3d.material(s3d.box("sissy_bar_post", 36, 36, 420), *CHROME), y=580, z=520)
        sissy_pad = s3d.at(s3d.material(s3d.box("sissy_bar_backrest", 220, 44, 180), *LEATHER), y=580, z=860)
        parts.extend([tank, seat, sissy_post, sissy_pad])

    # Raked chrome front forks + ape-hanger handlebars on steering group
    fork_l = s3d.at(s3d.material(s3d.box("raked_fork_l", 36, 44, 760), *CHROME), x=-110, y=-740, z=330, rx=24)
    fork_r = s3d.at(s3d.material(s3d.box("raked_fork_r", 36, 44, 760), *CHROME), x=110, y=-740, z=330, rx=24)
    triple_clamp = s3d.at(s3d.material(s3d.box("triple_clamp", 260, 120, 44), *CHROME), y=-620, z=920)
    bar_stem = s3d.at(s3d.material(s3d.box("handlebar_stem", 44, 44, 140), *CHROME), y=-620, z=940)
    ape_bar = s3d.at(s3d.material(s3d.box("ape_hanger_bar", 760, 32, 32), *CHROME), y=-620, z=1080)
    grip_l = s3d.at(s3d.material(s3d.box("ape_grip_l", 120, 44, 44), *RUBBER), x=-360, y=-620, z=1080)
    grip_r = s3d.at(s3d.material(s3d.box("ape_grip_r", 120, 44, 44), *RUBBER), x=360, y=-620, z=1080)
    steer_group = s3d.group("steer_fork_group", fork_l, fork_r, triple_clamp, bar_stem, ape_bar, grip_l, grip_r)
    s3d.joint("steer_fork", steer_group, on=s3d.bbox(spine, "-Y+Z"), kind="revolute", axis="Z", range=(-35, 35))
    parts.append(steer_group)

    return s3d.assembly("moto_chopper_longfork", *parts)
