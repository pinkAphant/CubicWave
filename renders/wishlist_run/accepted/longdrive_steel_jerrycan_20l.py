"""20-liter stamped steel NATO jerrycan with X-stamped sides and triple handles."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4C583E")
STEEL = ("steel", "#282C30")

WIDTH = 170
DEPTH = 350
HEIGHT = 470


def build():
    parts = []
    # Main stamped steel body (150 x 330 x 380)
    body = s3d.at(s3d.material(s3d.box("jerrycan_body", 150, 330, 380), *OLIVE), z=0)
    parts.append(body)

    # X-stamped side ribs (protruding 10 mm on +/-X -> total width 170 mm)
    for sx in (-1, 1):
        rib_x = sx * 79
        parts.append(s3d.at(s3d.material(s3d.box(f"rib_v_{sx}", 8, 24, 320), *OLIVE), x=rib_x, z=30))
        parts.append(s3d.at(s3d.material(s3d.box(f"rib_h_{sx}", 8, 280, 24), *OLIVE), x=rib_x, z=180))

    # Triple top grab handles (z = 380..470)
    for hy in (-100, 0, 100):
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_l_{hy}", 16, 24, 90), *OLIVE), x=-48, y=hy, z=380))
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_r_{hy}", 16, 24, 90), *OLIVE), x=48, y=hy, z=380))
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_top_{hy}", 112, 24, 16), *OLIVE), y=hy, z=454))

    # Cam-lock steel spout cap on top front
    with s3d.facets(10):
        spout = s3d.at(s3d.material(s3d.cylinder("spout_neck", 48, 44), *STEEL), x=0, y=-110, z=380)
        cap = s3d.at(s3d.material(s3d.cylinder("cam_lock_cap", 58, 26), *STEEL), x=0, y=-110, z=424)
        parts.extend([spout, cap])

    return s3d.assembly("longdrive_steel_jerrycan_20l", *parts)
