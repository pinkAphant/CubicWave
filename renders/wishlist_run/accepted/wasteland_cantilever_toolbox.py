"""Classic 5-tray cantilever steel mechanic's toolbox with scissor arms and pipe handles."""
import sand3d as s3d

RED = ("painted_metal", "#B32B24")
STEEL = ("brushed_steel", "#969CA2")
DARK = ("steel", "#2A2D32")


def build():
    parts = []
    # Base tray (540 x 260 x 68 at z=0)
    base_outer = s3d.at(s3d.material(s3d.box("toolbox_base", 540, 260, 68), *RED), z=0)
    base_cav = s3d.at(s3d.box("base_cav", 516, 236, 56), z=12)
    parts.append(s3d.cut(base_outer, base_cav))

    # 4 stepped folding trays linked by brushed_steel scissor arms
    with s3d.facets(8):
        for i in range(4):
            tz = 68 + i * 48
            tx = i * 24
            tray_outer = s3d.at(s3d.material(s3d.box(f"tray_{i}", 520, 240, 48), *RED), x=tx, z=tz)
            tray_cav = s3d.at(s3d.box(f"tray_cav_{i}", 496, 216, 36), x=tx, z=tz + 12)
            parts.append(s3d.cut(tray_outer, tray_cav))

            # Scissor arms connecting trays
            for sy in (-110, 110):
                arm = s3d.at(s3d.material(s3d.box(f"scissor_{i}_{sy}", 16, 16, 56), *STEEL), x=-240 + i * 12, y=sy, z=tz - 4)
                parts.append(arm)

    # Twin top pipe handles on +X end
    with s3d.facets(8):
        for hy in (-80, 80):
            post = s3d.at(s3d.material(s3d.cylinder(f"handle_post_{hy}", 16, 48), *STEEL), x=250, y=hy, z=232)
            parts.append(post)
        grip = s3d.at(s3d.material(s3d.cylinder("handle_grip", 20, 180), *DARK), x=250, y=-90, z=270, rx=90)
        parts.append(grip)

    return s3d.assembly("wasteland_cantilever_toolbox", *parts)
