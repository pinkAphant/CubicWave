"""obs_manhole_pop_hazard — 1100 x 1100 x 880 Pressurized Steam-Vent Street Manhole & Pop-Up Iron Lid Trap.

Beveled asphalt/iron street collar ring (1100 x 1100 x 140 mm at z = 0) with glowing
orange/white steam-vent pipes inside (z up to 880 mm with a hazard warning beacon pole
at the rear edge so total Z is 880 mm), and a heavy waffle-patterned 12-gon cast-iron
manhole cover (lid_pop, 32.0 kg, revolute X, range=(0, 75)) that flips upright like a
medieval wheel-eating bear trap!
"""
import json

import sand3d as s3d
from sand3d import materials as _smat

if not getattr(_smat.look, "_kind_patch", False):
    _orig_look = _smat.look

    def _look_with_kind(tag):
        values = _orig_look(tag)
        if tag is not None and "kind" not in values:
            values["kind"] = json.loads(tag).get("kind")
        return values

    _look_with_kind._kind_patch = True
    _smat.look = _look_with_kind

W, D, H = 1100, 1100, 880
ASPHALT_DARK = ("concrete", "#2c3035")
CAST_IRON = ("steel", "#454c54")
STEAM_ORANGE = ("painted_metal", "#f76707")
STEAM_WHITE = ("plastic", "#f1f3f5")
HAZARD_YELLOW = ("painted_metal", "#f2b705")
BRASS_VALVE = ("brass", "#d4af37")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 45.0, "lid_pop": 32.0},
    "colliderMode": "box",
    "root_extras": {
        "obstacleRole": "obs_manhole_pop_hazard",
        "tripImpulseNs": 280.0,
        "crashEffect": "front_axle_flip_catapult",
    },
}


def build():
    # Beveled asphalt street patch & cast-iron collar ring (1100 x 1100 x 140 mm at z = 0)
    asphalt_curb = s3d.chamfer(s3d.box("body", W, D, 76), 14)
    asphalt_rim_n = s3d.at(s3d.box("asphalt_rim_n", 960, 140, 64), x=0, y=440, z=76)
    asphalt_rim_s = s3d.at(s3d.box("asphalt_rim_s", 960, 140, 64), x=0, y=-440, z=76)
    asphalt_rim_e = s3d.at(s3d.box("asphalt_rim_e", 140, 740, 64), x=440, y=0, z=76)
    asphalt_rim_w = s3d.at(s3d.box("asphalt_rim_w", 140, 740, 64), x=-440, y=0, z=76)
    asphalt_base = s3d.material(
        s3d.join(asphalt_curb, asphalt_rim_n, asphalt_rim_s, asphalt_rim_e, asphalt_rim_w),
        *ASPHALT_DARK,
    )

    # Heavy 12-gon cast-iron street manhole seat collar & rear hinge block
    iron_collar = s3d.at(s3d.extrude("iron_collar_ring", s3d.polygon(12, 860), 68), z=72)
    hinge_block = s3d.at(s3d.box("rear_hinge_block", 240, 110, 96), x=0, y=380, z=72)
    guard_post_base = s3d.at(s3d.box("guard_post_base", 120, 120, 110), x=-420, y=420, z=76)
    iron_frame = s3d.material(
        s3d.join(iron_collar, hinge_block, guard_post_base),
        *CAST_IRON,
    )

    # Pressurized glowing orange steam-vent pipes + rear hazard warning beacon pole reaching exact z = 880 mm
    steam_riser_main = s3d.at(s3d.extrude("steam_riser_main", s3d.polygon(10, 150), 210), x=-130, y=-40, z=76)
    steam_manifold = s3d.at(s3d.box("steam_manifold", 340, 110, 90), x=20, y=-40, z=180)
    beacon_pole = s3d.at(s3d.box("beacon_pole", 54, 54, 610), x=-420, y=420, z=186)
    beacon_lantern_hood = s3d.at(s3d.box("beacon_hood", 124, 124, 84), x=-420, y=420, z=796)
    orange_pipes = s3d.material(
        s3d.join(steam_riser_main, steam_manifold, beacon_pole, beacon_lantern_hood),
        *STEAM_ORANGE,
    )

    # Pressurized white steam plumes & whistle chimney vents inside the pit
    plume_1 = s3d.at(s3d.extrude("steam_plume_1", s3d.polygon(8, 110), 180), x=140, y=-60, z=140)
    plume_2 = s3d.at(s3d.extrude("steam_plume_2", s3d.polygon(8, 90), 220), x=-130, y=90, z=140)
    beacon_bulb = s3d.at(s3d.box("beacon_bulb", 96, 96, 96), x=-420, y=420, z=700)
    white_steam = s3d.material(s3d.join(plume_1, plume_2, beacon_bulb), *STEAM_WHITE)

    # Brass relief valve handwheel inside pit + hazard yellow warning stripe plate on pole
    valve_wheel = s3d.material(
        s3d.at(s3d.extrude("relief_valve", s3d.polygon(8, 140), 32), x=20, y=-40, z=270),
        *BRASS_VALVE,
    )
    warning_plate = s3d.material(
        s3d.at(s3d.box("warning_plate", 180, 28, 220), x=-420, y=385, z=440),
        *HAZARD_YELLOW,
    )

    # Heavy waffle-patterned 12-gon cast-iron manhole cover (lid_pop, 32.0 kg, revolute X, range=(0, 75))
    # Rests slightly popped above the steam pit (z = 290..356 mm) ready to snap upright to 75 deg!
    lid_disc = s3d.at(s3d.extrude("lid_disc", s3d.polygon(12, 740), 44), x=0, y=0, z=290)
    waffle_rib_x1 = s3d.at(s3d.box("waffle_x1", 620, 36, 24), x=0, y=-150, z=334)
    waffle_rib_x2 = s3d.at(s3d.box("waffle_x2", 680, 36, 24), x=0, y=0, z=334)
    waffle_rib_x3 = s3d.at(s3d.box("waffle_x3", 620, 36, 24), x=0, y=150, z=334)
    waffle_rib_y1 = s3d.at(s3d.box("waffle_y1", 36, 620, 24), x=-150, y=0, z=334)
    waffle_rib_y2 = s3d.at(s3d.box("waffle_y2", 36, 680, 24), x=0, y=0, z=334)
    waffle_rib_y3 = s3d.at(s3d.box("waffle_y3", 36, 620, 24), x=150, y=0, z=334)
    hinge_arm = s3d.at(s3d.box("lid_hinge_arm", 160, 120, 38), x=0, y=330, z=294)

    lid_iron = s3d.material(
        s3d.join(
            lid_disc,
            waffle_rib_x1, waffle_rib_x2, waffle_rib_x3,
            waffle_rib_y1, waffle_rib_y2, waffle_rib_y3,
            hinge_arm,
        ),
        *CAST_IRON,
    )
    lid_badge = s3d.material(
        s3d.at(s3d.extrude("lid_center_badge", s3d.polygon(8, 180), 28), x=0, y=0, z=334),
        *HAZARD_YELLOW,
    )

    lid_group = s3d.group("lid_pop_grp", lid_iron, lid_badge)
    s3d.joint(
        "lid_pop",
        lid_group,
        on=s3d.bbox(iron_frame, "+Z"),
        kind="revolute",
        axis="X",
        range=(0, 75),
    )

    return s3d.assembly(
        "obs_manhole_pop_hazard",
        asphalt_base,
        iron_frame,
        orange_pipes,
        white_steam,
        valve_wheel,
        warning_plate,
        lid_group,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/obs_manhole_pop_hazard.glb")
