"""Wall-ready framed steel oval neon sign with glowing border and OPEN bar tubes."""
import sand3d as s3d

STEEL = ("steel", "#282C30")
NEON_PINK = ("light", "#FF4466")
NEON_CYAN = ("light", "#48E8FF")


def build():
    # Wall-ready framed steel oval neon sign seated at z=0
    # Elliptical outer ring (680 x 360) built from 12-gon points
    pts = []
    for i in range(12):
        import math
        ang = math.radians(i * 30)
        pts.append((int(round(340 * math.cos(ang))), int(round(180 * math.sin(ang)))))

    outer_ring = s3d.extrude("oval_neon_ring", s3d.poly(pts), 24)
    inner_pts = [(int(round(px * 0.92)), int(round(py * 0.88))) for px, py in pts]
    inner_cut = s3d.extrude("oval_ring_cut", s3d.poly(inner_pts), 30)
    outer_ring = s3d.at(s3d.material(s3d.cut(outer_ring, inner_cut), *NEON_PINK), z=0)

    # Backing steel plate seated at z=0
    back_plate = s3d.at(s3d.material(s3d.extrude("oval_backing_plate", s3d.poly(pts), 12), *STEEL), z=0)

    # Glowing cyan 'OPEN' bar tubes (>= 10 mm thick)
    letters = []
    # O
    letters.append(s3d.at(s3d.material(s3d.box("open_o_1", 14, 14, 110), *NEON_CYAN), x=-120, y=-12, z=125))
    letters.append(s3d.at(s3d.material(s3d.box("open_o_2", 14, 14, 110), *NEON_CYAN), x=-60, y=-12, z=125))
    letters.append(s3d.at(s3d.material(s3d.box("open_o_3", 74, 14, 14), *NEON_CYAN), x=-90, y=-12, z=221))
    letters.append(s3d.at(s3d.material(s3d.box("open_o_4", 74, 14, 14), *NEON_CYAN), x=-90, y=-12, z=111))
    # P
    letters.append(s3d.at(s3d.material(s3d.box("open_p_1", 14, 14, 110), *NEON_CYAN), x=-10, y=-12, z=125))
    letters.append(s3d.at(s3d.material(s3d.box("open_p_2", 54, 14, 14), *NEON_CYAN), x=10, y=-12, z=221))
    letters.append(s3d.at(s3d.material(s3d.box("open_p_3", 14, 14, 56), *NEON_CYAN), x=30, y=-12, z=179))
    letters.append(s3d.at(s3d.material(s3d.box("open_p_4", 54, 14, 14), *NEON_CYAN), x=10, y=-12, z=165))
    # E
    letters.append(s3d.at(s3d.material(s3d.box("open_e_1", 14, 14, 110), *NEON_CYAN), x=70, y=-12, z=125))
    letters.append(s3d.at(s3d.material(s3d.box("open_e_2", 54, 14, 14), *NEON_CYAN), x=90, y=-12, z=221))
    letters.append(s3d.at(s3d.material(s3d.box("open_e_3", 44, 14, 14), *NEON_CYAN), x=85, y=-12, z=173))
    letters.append(s3d.at(s3d.material(s3d.box("open_e_4", 54, 14, 14), *NEON_CYAN), x=90, y=-12, z=111))
    # N
    letters.append(s3d.at(s3d.material(s3d.box("open_n_1", 14, 14, 110), *NEON_CYAN), x=140, y=-12, z=125))
    letters.append(s3d.at(s3d.material(s3d.box("open_n_2", 14, 14, 110), *NEON_CYAN), x=200, y=-12, z=125))
    letters.append(s3d.at(s3d.material(s3d.box("open_n_3", 74, 14, 14), *NEON_CYAN), x=170, y=-12, z=221))

    return s3d.assembly("neon_sign_open_oval", back_plate, outer_ring, *letters)
