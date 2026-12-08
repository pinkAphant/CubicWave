"""Yellow highway curve chevron sign with U-post and bold arrow."""
import sand3d as s3d

STEEL = ("steel", "#9AA2AA")
YELLOW = ("painted_metal", "#E4B424")
BLACK = ("painted_metal", "#222428")


def build():
    parts = []
    # U-post: two vertical steel posts + top crossbar
    for sx in (-260, 260):
        parts.append(s3d.at(s3d.material(s3d.box(f"u_post_{sx}", 40, 40, 1940), *STEEL), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("u_crossbar", 560, 40, 40), *STEEL), z=1940))

    # Yellow vertical sign panel (620 x 24 x 620)
    parts.append(s3d.at(s3d.material(s3d.box("sign_panel", 620, 24, 620), *YELLOW), y=-32, z=1280))

    # Bold black chevron arrow (3 prismatic segments, stepped in Y to avoid coplanar Z-fighting)
    parts.append(s3d.at(s3d.material(s3d.box("chev_left", 220, 12, 48), *BLACK), x=-110, y=-48, z=1560, ry=-45))
    parts.append(s3d.at(s3d.material(s3d.box("chev_mid", 120, 12, 48), *BLACK), y=-50, z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("chev_right", 220, 12, 48), *BLACK), x=110, y=-48, z=1560, ry=45))

    return s3d.assembly("roadside_curve_chevron_sign", *parts)
