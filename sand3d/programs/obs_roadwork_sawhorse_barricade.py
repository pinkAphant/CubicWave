"""obs_roadwork_sawhorse_barricade — 2200 x 700 x 1050 "WET CEMENT / DETOUR" Striped A-Frame Sawhorse Barricade & Tar Bucket.

Wide 2200 mm A-frame timber sawhorse legs (700 mm deep) with double horizontal
safety-orange and chalk-white diagonal hazard cross-boards, a spilled bucket of
sticky black road tar at the base, and a top-mounted spinning amber hazard strobe
lantern (beacon_flash, 1.5 kg, revolute Z, range=(0, 90), top at z = 1050 mm).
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

W, D, H = 2200, 700, 1050
TIMBER_PINE = ("pine", "#c49a52")
SAFETY_ORANGE = ("painted_metal", "#f76707")
CHALK_WHITE = ("painted_metal", "#f8f9fa")
TAR_BLACK = ("rubber", "#181a1c")
BUCKET_STEEL = ("brushed_steel", "#7c858e")
AMBER_LENS = ("plastic", "#f2b705")
BRASS_MOUNT = ("brass", "#d4af37")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 28.0, "beacon_flash": 1.5},
    "colliderMode": "box",
    "root_extras": {
        "obstacleRole": "obs_roadwork_sawhorse_barricade",
        "tripImpulseNs": 185.0,
        "crashEffect": "sticky_tar_slow_barricade_splinter",
    },
}


def build():
    # Overall bounds: X in [-1100, +1100] = 2200 mm, Y in [-350, +350] = 700 mm, Z in [0, 1050] = 1050 mm
    # Left & Right A-frame timber sawhorse legs spanning exact Y in [-350, +350] = 700 mm at z = 0
    skid_l = s3d.at(s3d.box("body", 96, D, 48), x=-880, y=0, z=0)
    skid_r = s3d.at(s3d.box("skid_r", 96, D, 48), x=880, y=0, z=0)

    # Stepped A-frame legs rising from the skids to z = 880 mm
    leg_lf_low = s3d.at(s3d.box("leg_lf_low", 84, 110, 420), x=-880, y=-220, z=48)
    leg_lb_low = s3d.at(s3d.box("leg_lb_low", 84, 110, 420), x=-880, y=220, z=48)
    leg_lf_hi = s3d.at(s3d.box("leg_lf_hi", 84, 110, 412), x=-880, y=-110, z=468)
    leg_lb_hi = s3d.at(s3d.box("leg_lb_hi", 84, 110, 412), x=-880, y=110, z=468)
    brace_l = s3d.at(s3d.box("brace_l", 92, 480, 64), x=-880, y=0, z=340)

    leg_rf_low = s3d.at(s3d.box("leg_rf_low", 84, 110, 420), x=880, y=-220, z=48)
    leg_rb_low = s3d.at(s3d.box("leg_rb_low", 84, 110, 420), x=880, y=220, z=48)
    leg_rf_hi = s3d.at(s3d.box("leg_rf_hi", 84, 110, 412), x=880, y=-110, z=468)
    leg_rb_hi = s3d.at(s3d.box("leg_rb_hi", 84, 110, 412), x=880, y=110, z=468)
    brace_r = s3d.at(s3d.box("brace_r", 92, 480, 64), x=880, y=0, z=340)

    # Top A-frame apex blocks and center lantern mount pedestal at z = 820..888 mm
    apex_l = s3d.at(s3d.box("apex_l", 110, 180, 68), x=-880, y=0, z=820)
    apex_r = s3d.at(s3d.box("apex_r", 110, 180, 68), x=880, y=0, z=820)
    center_post = s3d.at(s3d.box("center_post", 110, 120, 560), x=0, y=0, z=328)

    timber_frame = s3d.join(
        skid_l, skid_r,
        leg_lf_low, leg_lb_low, leg_lf_hi, leg_lb_hi, brace_l,
        leg_rf_low, leg_rb_low, leg_rf_hi, leg_rb_hi, brace_r,
        apex_l, apex_r, center_post,
    )
    s3d.material(timber_frame, *TIMBER_PINE)

    # Double horizontal cross-boards spanning exact X in [-1100, +1100] = 2200 mm
    board_top = s3d.at(s3d.box("cross_board_top", W, 72, 210), x=0, y=0, z=630)
    board_bot = s3d.at(s3d.box("cross_board_bot", W, 72, 180), x=0, y=0, z=360)
    orange_boards = s3d.material(s3d.join(board_top, board_bot), *SAFETY_ORANGE)

    # Chalk-white hazard warning stripe chevrons across both horizontal cross-boards
    stripes = []
    for idx, sx in enumerate((-820, -410, 0, 410, 820)):
        stripes.append(s3d.at(s3d.box(f"stripe_top_{idx}", 190, 84, 190), x=sx, y=0, z=640))
        stripes.append(s3d.at(s3d.box(f"stripe_bot_{idx}", 190, 84, 160), x=sx, y=0, z=370))
    white_stripes = s3d.material(s3d.join(*stripes), *CHALK_WHITE)

    # Tipped steel road-tar bucket at the base + sticky black tar puddle on the asphalt (z = 0)
    tar_bucket = s3d.material(
        s3d.join(
            s3d.at(s3d.box("tar_bucket_drum", 290, 260, 250), x=-320, y=-180, z=18),
            s3d.at(s3d.box("tar_bucket_rim", 36, 280, 270), x=-175, y=-180, z=12),
        ),
        *BUCKET_STEEL,
    )
    tar_puddle = s3d.material(
        s3d.join(
            s3d.at(s3d.box("tar_puddle_main", 740, 480, 24), x=90, y=-100, z=0),
            s3d.at(s3d.box("tar_puddle_lobe", 480, 560, 18), x=320, y=-60, z=0),
            s3d.at(s3d.box("tar_bucket_ooze", 220, 220, 110), x=-160, y=-180, z=20),
        ),
        *TAR_BLACK,
    )

    # Top-mounted spinning amber hazard strobe lantern (beacon_flash, 1.5 kg, revolute Z, range=(0, 90), top at z = 1050 mm)
    beacon_collar = s3d.material(
        s3d.at(s3d.box("beacon_collar", 156, 156, 36), x=0, y=0, z=888),
        *BRASS_MOUNT,
    )
    beacon_lens = s3d.material(
        s3d.at(s3d.extrude("beacon_amber_lens", s3d.polygon(10, 148), 96), x=0, y=0, z=924),
        *AMBER_LENS,
    )
    beacon_cap = s3d.material(
        s3d.Join if False else s3d.join(
            s3d.at(s3d.box("beacon_top_hood", 164, 164, 30), x=0, y=0, z=1020),
            s3d.at(s3d.box("beacon_guard_bar", 184, 36, 110), x=0, y=0, z=924),
        ),
        *SAFETY_ORANGE,
    )

    beacon_group = s3d.group("beacon_flash_grp", beacon_collar, beacon_lens, beacon_cap)
    s3d.joint(
        "beacon_flash",
        beacon_group,
        on=s3d.bbox(timber_frame, "+Z"),
        kind="revolute",
        axis="Z",
        range=(0, 90),
    )

    return s3d.assembly(
        "obs_roadwork_sawhorse_barricade",
        timber_frame,
        orange_boards,
        white_stripes,
        tar_bucket,
        tar_puddle,
        beacon_group,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/obs_roadwork_sawhorse_barricade.glb")
