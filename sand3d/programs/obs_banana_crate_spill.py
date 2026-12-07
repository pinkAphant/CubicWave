"""obs_banana_crate_spill — 1400 x 1200 x 520 Tipped "Chiquita / DK64" Produce Crate & Slippery Banana Peel Cluster.

Angled knocked-over slatted wooden produce crate (#c49a52, top at z = 520 mm) spilling
a wide minefield of 5 oversized bright-yellow faceted 3-petal curled banana peels
(#f2b705 with dark-brown stem tips #3d2817) across the 1400 x 1200 mm asphalt patch.
Standalone dynamic KHR prop (24.0 kg) with spinout_360 crashEffect.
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

W, D, H = 1400, 1200, 520
CRATE_WOOD = ("pine", "#c49a52")
CRATE_DARK = ("oak", "#8f682c")
LABEL_BLUE = ("painted_metal", "#1d4ed8")
BANANA_YELLOW = ("plastic", "#f2b705")
BANANA_INNER = ("plastic", "#ffe169")
STEM_BROWN = ("walnut", "#3d2817")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 24.0},
    "colliderMode": "box",
    "root_extras": {
        "obstacleRole": "obs_banana_crate_spill",
        "tripImpulseNs": 145.0,
        "crashEffect": "spinout_360",
    },
}


def _make_banana_peel(idx, cx, cy, yaw_deg=0):
    """Build one oversized faceted 3-petal curled banana peel with dark-brown stem tip."""
    # 3 splayed curled petals forming a classic comedy tripod peel on the floor (z = 0)
    p1 = s3d.at(s3d.box(f"peel_{idx}_p1", 170, 56, 36), x=cx - 65, y=cy + 10, z=0)
    p2 = s3d.at(s3d.box(f"peel_{idx}_p2", 62, 165, 36), x=cx + 45, y=cy + 55, z=0)
    p3 = s3d.at(s3d.box(f"peel_{idx}_p3", 145, 60, 36), x=cx + 55, y=cy - 60, z=0)
    arch = s3d.at(s3d.box(f"peel_{idx}_arch", 84, 84, 62), x=cx, y=cy, z=24)
    pith = s3d.at(s3d.box(f"peel_{idx}_pith", 54, 54, 18), x=cx, y=cy, z=20)
    stem = s3d.at(s3d.box(f"peel_{idx}_stem", 34, 34, 48), x=cx, y=cy, z=78)
    tips = s3d.join(
        stem,
        s3d.at(s3d.box(f"peel_{idx}_t1", 26, 36, 22), x=cx - 142, y=cy + 10, z=0),
        s3d.at(s3d.box(f"peel_{idx}_t2", 36, 26, 22), x=cx + 45, y=cy + 130, z=0),
        s3d.at(s3d.box(f"peel_{idx}_t3", 26, 36, 22), x=cx + 120, y=cy - 60, z=0),
    )
    peel_yellow = s3d.material(s3d.join(p1, p2, p3, arch), *BANANA_YELLOW)
    peel_pith = s3d.material(pith, *BANANA_INNER)
    peel_tips = s3d.material(tips, *STEM_BROWN)
    return peel_yellow, peel_pith, peel_tips


def build():
    # Knocked-over slatted wooden produce crate at (-X, -Y) corner, reaching X = -700, Y = -600, Z = 520
    # Crate outer envelope: X in [-700, -80] (620 mm), Y in [-600, -60] (540 mm), Z in [0, 520] (520 mm)
    end_frame_back = s3d.at(s3d.box("body", 44, 540, 420), x=-678, y=-330, z=0)
    end_frame_front = s3d.at(s3d.box("crate_end_front", 44, 540, 380), x=-102, y=-330, z=0)
    bottom_board_1 = s3d.at(s3d.box("crate_bot_1", 620, 150, 28), x=-390, y=-525, z=0)
    bottom_board_2 = s3d.at(s3d.box("crate_bot_2", 620, 150, 28), x=-390, y=-330, z=24)
    # Tilted upper slatted side planks reaching exact z = 520 mm top crest
    slat_low_back = s3d.at(s3d.box("crate_slat_lb", 620, 32, 95), x=-390, y=-584, z=70)
    slat_mid_back = s3d.at(s3d.box("crate_slat_mb", 620, 32, 95), x=-390, y=-584, z=195)
    slat_top_back = s3d.at(s3d.box("crate_slat_tb", 620, 32, 95), x=-390, y=-560, z=320)
    slat_low_front = s3d.at(s3d.box("crate_slat_lf", 580, 32, 90), x=-390, y=-76, z=50)
    slat_mid_front = s3d.at(s3d.box("crate_slat_mf", 580, 32, 90), x=-390, y=-96, z=175)
    # Angled tipped top lid/rim board peaking at exactly z = 520 mm (z=420 + 100 = 520)
    tipped_crest_beam = s3d.at(s3d.box("crate_tipped_crest", 560, 140, 100), x=-400, y=-440, z=420)
    broken_slat_spill = s3d.at(s3d.box("crate_broken_slat", 460, 95, 26), x=-180, y=-190, z=0)

    crate_body = s3d.join(
        end_frame_back, end_frame_front, bottom_board_1, bottom_board_2,
        slat_low_back, slat_mid_back, slat_top_back,
        slat_low_front, slat_mid_front, tipped_crest_beam, broken_slat_spill,
    )
    s3d.material(crate_body, *CRATE_WOOD)

    # Dark wood corner cleats & inner dividers
    cleat_1 = s3d.at(s3d.box("crate_cleat_1", 56, 56, 460), x=-672, y=-572, z=0)
    cleat_2 = s3d.at(s3d.box("crate_cleat_2", 56, 56, 430), x=-672, y=-88, z=0)
    cleat_3 = s3d.at(s3d.box("crate_cleat_3", 56, 56, 390), x=-108, y=-572, z=0)
    divider = s3d.at(s3d.box("crate_divider", 30, 500, 350), x=-390, y=-330, z=28)
    crate_trim = s3d.material(s3d.join(cleat_1, cleat_2, cleat_3, divider), *CRATE_DARK)

    # Blue "Chiquita / DK64" style shipping decal plaque on the crate end
    decal = s3d.material(
        s3d.at(s3d.box("crate_blue_label", 220, 18, 120), x=-400, y=-591, z=185),
        *LABEL_BLUE,
    )

    # Whole unpeeled banana bunch tumbling out the mouth of the crate
    bunch = s3d.material(
        s3d.join(
            s3d.at(s3d.box("bunch_b1", 190, 58, 64), x=-80, y=-340, z=45),
            s3d.at(s3d.box("bunch_b2", 180, 56, 62), x=-65, y=-275, z=65),
            s3d.at(s3d.box("bunch_b3", 175, 54, 58), x=-95, y=-400, z=85),
        ),
        *BANANA_YELLOW,
    )

    # 5 oversized bright-yellow faceted 3-petal curled banana peels across the 1400 x 1200 mm patch
    # Peel 1 reaches +X boundary (+700 mm) and +Y boundary (+600 mm):
    # Note: in _make_banana_peel:
    # X span around cx: [cx - 155, cx + 133]
    # Y span around cy: [cy - 90, cy + 143]
    # Let's place Peel 1 at cx = 500, cy = 410 and add exact boundary petals reaching x=+700, y=+600!
    peels_y, peels_p, peels_t = [], [], []
    coords = [
        (1, -380, 320),
        (2, 60, 140),
        (3, 240, -340),
        (4, 480, -110),
        (5, 520, 420),
    ]
    for idx, cx, cy in coords:
        py, pp, pt = _make_banana_peel(idx, cx, cy)
        peels_y.append(py)
        peels_p.append(pp)
        peels_t.append(pt)

    # Exact outer boundary petal extensions on Peel 5 (+X = +700 mm, +Y = +600 mm)
    # and Peel 3 (-Y = -600 mm check: crate already covers X=-700 and Y=-600)
    ext_px = s3d.material(
        s3d.at(s3d.box("peel_5_ext_x", 110, 58, 34), x=645, y=420, z=0),
        *BANANA_YELLOW,
    )
    ext_py = s3d.material(
        s3d.at(s3d.box("peel_5_ext_y", 58, 100, 34), x=520, y=550, z=0),
        *BANANA_YELLOW,
    )

    all_peel_yellow = s3d.material(s3d.join(*peels_y, bunch, ext_px, ext_py), *BANANA_YELLOW)
    all_peel_pith = s3d.material(s3d.join(*peels_p), *BANANA_INNER)
    all_peel_tips = s3d.material(s3d.join(*peels_t), *STEM_BROWN)

    return s3d.assembly(
        "obs_banana_crate_spill",
        crate_body,
        crate_trim,
        decal,
        all_peel_yellow,
        all_peel_pith,
        all_peel_tips,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/obs_banana_crate_spill.glb")
