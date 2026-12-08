"""Heavy stoneware skull tankard mug with recessed eye sockets and nasal cavity."""
import sand3d as s3d

WIDTH = 128
DEPTH = 106
HEIGHT = 122
BONE = ("ceramic", "#D8CEBA")
DARK = ("ceramic", "#2A2624")


def build():
    parts = []
    with s3d.facets(12):
        # Lower skull jaw / mug body seated at z=0
        jaw = s3d.at(s3d.material(s3d.cylinder("skull_jaw", 88, 42), *BONE), x=0, y=0, z=0)
        # Upper cranium mug body (hollowed for liquid)
        cranium = s3d.at(s3d.material(s3d.cylinder("skull_cranium", 96, 68), *BONE), x=0, y=0, z=42)
        cranium_cav = s3d.at(s3d.cylinder("cranium_cavity", 76, 56), x=0, y=0, z=56)
        cranium = s3d.cut(cranium, cranium_cav)
        parts.extend([jaw, cranium])

    # Recessed dark eye sockets & nasal cavity on front (-Y)
    for sx in (-22, 22):
        socket = s3d.at(s3d.material(s3d.box(f"eye_socket_{sx}", 22, 14, 22), *DARK), x=sx, y=-42, z=68)
        parts.append(socket)
    nasal = s3d.at(s3d.material(s3d.wedge("nasal_cavity", 16, 14, 18), *DARK), x=0, y=-44, z=52)
    parts.append(nasal)

    # Tooth ridge along lower jaw front
    tooth_ridge = s3d.at(s3d.material(s3d.box("tooth_ridge", 56, 12, 14), *BONE), x=0, y=-42, z=24)
    parts.append(tooth_ridge)

    # Spine-shaped handle on +X side (spanning x=44..128 -> total width 128 mm)
    h_top = s3d.at(s3d.material(s3d.box("handle_top", 44, 16, 14), *BONE), x=66, y=0, z=92)
    h_bot = s3d.at(s3d.material(s3d.box("handle_bot", 44, 16, 14), *BONE), x=66, y=0, z=24)
    h_out = s3d.at(s3d.material(s3d.box("handle_outer", 16, 18, 82), *BONE), x=80, y=0, z=24)
    parts.extend([h_top, h_bot, h_out])

    return s3d.assembly("mug_skull_stoneware", *parts)
