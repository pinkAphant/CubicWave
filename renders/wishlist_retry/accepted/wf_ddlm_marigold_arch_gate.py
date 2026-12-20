"""Grand cempasuchil marigold festival arch with twin timber posts, garlands, and swinging gate."""
import sand3d as s3d

PINE = ("pine", "#8C5E34")
MARIGOLD_ORANGE = ("plastic", "#F58A14")
MARIGOLD_YELLOW = ("plastic", "#F2C428")
BONE = ("ceramic", "#F0EAE0")
IRON = ("steel", "#3A3E44")

W, D, H = 2400, 520, 2500


def build():
    parts = []
    # Twin pine timber posts at x = +/-1080 (width 240 mm -> outer edges at +/-1200)
    for side, px in [("left", -1080), ("right", 1080)]:
        post = s3d.at(
            s3d.material(s3d.box(f"timber_post_{side}", 240, 240, 2160), *PINE),
            x=px,
            y=0,
            z=0,
        )
        parts.append(post)

    # Top crossbeam spanning full 2400 mm width at z=2160..2320
    crossbeam = s3d.at(
        s3d.material(s3d.box("festival_crossbeam", W, 260, 160), *PINE),
        x=0,
        y=0,
        z=2160,
    )
    parts.append(crossbeam)

    # Crown marigold crest reaching z=2500
    with s3d.facets(8):
        crown = s3d.at(
            s3d.material(s3d.sphere("marigold_crown", 220), *MARIGOLD_ORANGE),
            x=0,
            y=0,
            z=2280,
        )
        parts.append(crown)

    # Dense marigold garlands wrapped on posts + hanging skulls
    with s3d.facets(6):
        for side, px in [("left", -1080), ("right", 1080)]:
            for gz in (420, 980, 1540):
                garland = s3d.at(
                    s3d.material(s3d.cylinder(f"marigold_garland_{side}_{gz}", 280, 140), *MARIGOLD_ORANGE),
                    x=px,
                    y=0,
                    z=gz,
                )
                parts.append(garland)

            skull = s3d.at(
                s3d.material(s3d.box(f"hanging_skull_{side}", 110, 90, 120), *BONE),
                x=px,
                y=-140,
                z=1720,
            )
            parts.append(skull)

    # Swinging marigold-framed gate leaf on `gate_hinge` (1920 x 60 x 2040)
    gate_frame_l = s3d.at(s3d.material(s3d.box("gate_stile_l", 80, 60, 2040), *PINE), x=-920, y=0, z=0)
    gate_frame_r = s3d.at(s3d.material(s3d.box("gate_stile_r", 80, 60, 2040), *PINE), x=920, y=0, z=0)
    gate_rail_b = s3d.at(s3d.material(s3d.box("gate_rail_b", 1760, 50, 80), *PINE), x=0, y=0, z=80)
    gate_rail_t = s3d.at(s3d.material(s3d.box("gate_rail_t", 1760, 50, 80), *PINE), x=0, y=0, z=1960)
    gate_marigold = s3d.at(s3d.material(s3d.box("gate_marigold_band", 1760, 40, 220), *MARIGOLD_YELLOW), x=0, y=0, z=1020)
    gate_leaf = s3d.group("marigold_gate_leaf", gate_frame_l, gate_frame_r, gate_rail_b, gate_rail_t, gate_marigold)

    hinge = s3d.joint(
        "gate_hinge",
        gate_leaf,
        on=s3d.bbox(parts[0], "+X-Z"),
        kind="revolute",
        axis="Z",
        range=(0, 100),
    )
    parts.append(hinge)

    return s3d.assembly("wf_ddlm_marigold_arch_gate", *parts)
