"""Cylindrical bunker spore-filter canister pod with dual duct elbows and gauge."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
OLIVE = ("painted_metal", "#4C583E")
BRASS = ("brass", "#C49A42")
GAUGE_FACE = ("ceramic", "#E8E4D8")

WIDTH = 820
DEPTH = 820
HEIGHT = 1480


def build():
    parts = []
    with s3d.facets(18):
        # Tripod steel base ring at z=0..60
        base_ring = s3d.at(
            s3d.material(s3d.tube("tripod_base_ring", 740, 620, 60), *STEEL),
            z=0,
        )
        parts.append(base_ring)

        # 3 angled steel tripod legs connecting base ring to vessel
        for i, (lx, ly) in enumerate([(-280, -160), (280, -160), (0, 290)]):
            leg = s3d.at(
                s3d.material(s3d.box(f"tripod_leg_{i}", 48, 48, 240), *STEEL),
                x=lx,
                y=ly,
                z=50,
            )
            parts.append(leg)

        # Vertical olive pressure vessel (d=620, z=220..1320)
        vessel = s3d.at(
            s3d.material(s3d.cylinder("olive_pressure_vessel", 620, 1100), *OLIVE),
            z=220,
        )
        top_cap = s3d.at(
            s3d.material(s3d.dome("vessel_top_cap", 620, 160), *OLIVE),
            z=1320,
        )
        parts.extend([vessel, top_cap])

        # Dual flanged duct elbows on sides (spanning x=-410..+410 = 820 mm)
        for side, sx in [("left", -1), ("right", 1)]:
            flange = s3d.at(
                s3d.material(s3d.cylinder(f"duct_flange_{side}", 220, 36), *STEEL),
                x=sx * 392,
                y=0,
                z=760,
                ry=90 * sx,
            )
            elbow = s3d.at(
                s3d.material(s3d.cylinder(f"duct_elbow_{side}", 160, 180), *OLIVE),
                x=sx * 280,
                y=0,
                z=760,
                ry=90 * sx,
            )
            parts.extend([flange, elbow])

        # Brass differential pressure gauge on front (-Y)
        gauge_stem = s3d.at(
            s3d.material(s3d.cylinder("gauge_stem", 36, 80), *BRASS),
            x=0,
            y=-290,
            z=920,
            rx=90,
        )
        gauge_body = s3d.at(
            s3d.material(s3d.cylinder("gauge_body", 140, 56), *BRASS),
            x=0,
            y=-330,
            z=920,
            rx=90,
        )
        gauge_face = s3d.at(
            s3d.material(s3d.cylinder("gauge_face", 116, 12), *GAUGE_FACE),
            x=0,
            y=-380,
            z=920,
            rx=90,
        )
        parts.extend([gauge_stem, gauge_body, gauge_face])

    return s3d.assembly("hazmat_spore_filter_pod", *parts)
