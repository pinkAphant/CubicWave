"""obs_fire_hydrant_geyser — 520 x 520 x 920 Cast-Iron Municipal Fire Hydrant + High-Pressure Water Geyser Valve.

Classic Dreamcast/Vice-City fire-engine-red (#b81d24) fluted 12-gon cast-iron hydrant
with bolted base flange (520 x 520 mm), twin side hose nozzles, dome bonnet + pentagon
top nut at z = 920 mm, and a spinning/pop-off front main streamer nozzle cap (cap_spin,
3.0 kg, revolute Y, range=(0, 90)) that erupts a 6-meter vertical water geyser launching
derby cars skyward on impact.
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

W, D, H = 520, 520, 920
HYDRANT_RED = ("painted_metal", "#b81d24")
IRON_DARK = ("steel", "#3b4248")
BRASS_NOZZLE = ("brass", "#d4af37")
CHROME_CHAIN = ("chrome", "#d8dee9")
WATER_BLUE = ("plastic", "#00a8e8")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 68.0, "cap_spin": 3.0},
    "colliderMode": "box",
    "root_extras": {
        "obstacleRole": "obs_fire_hydrant_geyser",
        "tripImpulseNs": 320.0,
        "crashEffect": "geyser_launch_up",
    },
}


def build():
    # Bolted street base plate and buried flange collar: 460 x 520 mm in Y, side nozzle caps reach X = [-260, +260] (520 mm)
    # Wait: make base pavement apron 520 x 520 x 44 mm at z = 0 so both X and Y are exact 520 mm!
    base_plate = s3d.chamfer(s3d.box("body", W, D, 44), 10)
    lower_flange = s3d.at(s3d.extrude("lower_flange", s3d.polygon(12, 380), 56), z=44)
    # Fluted 12-gon cast-iron main barrel rising from z = 100 to z = 660 mm
    main_barrel = s3d.at(s3d.extrude("main_barrel", s3d.polygon(12, 290), 560), z=100)
    upper_collar = s3d.at(s3d.extrude("upper_collar", s3d.polygon(12, 340), 54), z=660)
    # Dome bonnet tier + top pentagon operating nut reaching exact z = 920 mm
    bonnet_lower = s3d.at(s3d.extrude("bonnet_lower", s3d.polygon(12, 270), 96), z=714)
    bonnet_dome = s3d.at(s3d.extrude("bonnet_dome", s3d.polygon(12, 190), 62), z=810)

    # Fluted vertical ribs around barrel
    rib_n = s3d.at(s3d.box("rib_n", 36, 316, 480), z=140)
    rib_e = s3d.at(s3d.box("rib_e", 316, 36, 480), z=140)

    # Twin side 2.5-inch hose outlet bosses along +/-X (within [-260, +260] mm)
    side_boss_l = s3d.at(s3d.box("side_boss_l", 90, 130, 130), x=-175, z=430)
    side_boss_r = s3d.at(s3d.box("side_boss_r", 90, 130, 130), x=175, z=430)

    # Front main pumper streamer outlet housing (-Y face)
    front_boss = s3d.at(s3d.box("front_boss", 170, 80, 170), y=-160, z=390)

    hydrant_body = s3d.join(
        base_plate, lower_flange, main_barrel, upper_collar,
        bonnet_lower, bonnet_dome, rib_n, rib_e,
        side_boss_l, side_boss_r, front_boss,
    )
    s3d.material(hydrant_body, *HYDRANT_RED)

    # Cast-iron base flange bolts + side hose hex caps + top operating nut at z = 872..920 mm
    bolt_fl = s3d.at(s3d.box("bolt_fl", 36, 36, 32), x=-195, y=-195, z=44)
    bolt_fr = s3d.at(s3d.box("bolt_fr", 36, 36, 32), x=195, y=-195, z=44)
    bolt_bl = s3d.at(s3d.box("bolt_bl", 36, 36, 32), x=-195, y=195, z=44)
    bolt_br = s3d.at(s3d.box("bolt_br", 36, 36, 32), x=195, y=195, z=44)
    side_cap_l = s3d.at(s3d.box("side_cap_l", 40, 110, 110), x=-240, z=440)
    side_cap_r = s3d.at(s3d.box("side_cap_r", 40, 110, 110), x=240, z=440)
    iron_parts = s3d.material(
        s3d.join(bolt_fl, bolt_fr, bolt_bl, bolt_br, side_cap_l, side_cap_r),
        *IRON_DARK,
    )

    # Brass threads, top operating pentagon nut (reaching exact z = 920 mm), and side lug ears
    top_nut = s3d.at(s3d.extrude("top_pentagon_nut", s3d.polygon(5, 86), 48), z=872)
    brass_ring_front = s3d.at(s3d.box("brass_ring_front", 148, 24, 148), y=-212, z=401)
    brass_parts = s3d.material(s3d.join(top_nut, brass_ring_front), *BRASS_NOZZLE)

    # High-pressure geyser water spray ring peeking around the valve seat
    geyser_seal = s3d.material(
        s3d.at(s3d.box("geyser_seal", 132, 16, 132), y=-220, z=409),
        *WATER_BLUE,
    )

    # Retention chain bar on side
    chain_bar = s3d.material(
        s3d.at(s3d.box("chain_bar", 260, 18, 18), y=-135, z=370),
        *CHROME_CHAIN,
    )

    # Spinning/pop-off front main streamer nozzle cap (cap_spin, 3.0 kg, revolute Y, range=(0, 90))
    # Centered at (x=0, z=475), Y in [-260, -216] so rotating 90 deg around Y keeps X and Z bounds well inside 520 x 920
    cap_disc = s3d.material(
        s3d.at(s3d.box("cap_disc", 156, 32, 156), y=-236, z=397),
        *HYDRANT_RED,
    )
    cap_ears = s3d.material(
        s3d.join(
            s3d.at(s3d.box("cap_ear_h", 204, 22, 36), y=-242, z=457),
            s3d.at(s3d.box("cap_ear_v", 36, 22, 204), y=-242, z=373),
            s3d.at(s3d.box("cap_nut_center", 58, 36, 58), y=-242, z=446),
        ),
        *BRASS_NOZZLE,
    )

    cap_group = s3d.group("cap_spin_grp", cap_disc, cap_ears)
    s3d.joint(
        "cap_spin",
        cap_group,
        on=s3d.bbox(hydrant_body, "-Y"),
        kind="revolute",
        axis="Y",
        range=(0, 90),
    )

    return s3d.assembly(
        "obs_fire_hydrant_geyser",
        hydrant_body,
        iron_parts,
        brass_parts,
        geyser_seal,
        chain_bar,
        cap_group,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/obs_fire_hydrant_geyser.glb")
