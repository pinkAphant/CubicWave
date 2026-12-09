"""Cylindrical bunker spore-filter canister pod with dual duct elbows and pressure gauge."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
OLIVE = ("painted_metal", "#4C583E")
BRASS = ("brass", "#C49A42")
GAUGE_FACE = ("ceramic", "#EAE4D0")


def build():
    parts = []
    with s3d.facets(18):
        # Tripod steel base ring at z=0
        base_ring = s3d.at(s3d.material(s3d.tube("tripod_base_ring", 760, 620, 60), *STEEL), z=0)
        parts.append(base_ring)

        # 3 angled steel support legs connecting base ring to pressure vessel
        for i, (lx, ly) in enumerate([(-260, -150), (260, -150), (0, 280)]):
            leg = s3d.at(s3d.material(s3d.box(f"support_leg_{i}", 48, 48, 260), *STEEL), x=lx, y=ly, z=60)
            parts.append(leg)

        # Vertical olive pressure vessel (d=680, z=280..1280)
        vessel = s3d.at(s3d.material(s3d.cylinder("pressure_vessel", 680, 1000), *OLIVE), z=280)
        vessel_top = s3d.at(s3d.material(s3d.dome("vessel_dome_top", 680, 120), *OLIVE), z=1280)
        parts.extend([vessel, vessel_top])

        # Dual flanged duct elbows (left & right)
        for side, sx in [("left", -1), ("right", 1)]:
            flange = s3d.at(s3d.material(s3d.cylinder(f"duct_flange_{side}", 220, 40), *STEEL), x=sx * 340, z=820, ry=sx * 90)
            elbow = s3d.at(s3d.material(s3d.cylinder(f"duct_elbow_{side}", 160, 220), *OLIVE), x=sx * 380, z=820, ry=sx * 90)
            parts.extend([flange, elbow])

        # Brass differential pressure gauge on front (-Y)
        gauge_body = s3d.at(s3d.material(s3d.cylinder("dp_gauge_body", 140, 60), *BRASS), y=-340, z=920, rx=90)
        gauge_face = s3d.at(s3d.material(s3d.cylinder("dp_gauge_face", 116, 16), *GAUGE_FACE), y=-396, z=920, rx=90)
        parts.extend([gauge_body, gauge_face])

    return s3d.assembly("hazmat_spore_filter_pod", *parts)
