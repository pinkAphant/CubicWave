"""Self-healing green cutting mat with acrylic quilting ruler and rotary cutter."""
import sand3d as s3d

MAT_W = 450
MAT_D = 300
MAT_H = 10

RULER_W = 220
RULER_D = 160
RULER_H = 10

CUTTER_H = 28


def build():
    parts = []
    # Self-healing green cutting mat with grid lines
    mat = s3d.at(s3d.material(s3d.box("cutting_mat", MAT_W, MAT_D, MAT_H), "rubber", color="#1f6b4e"), z=0)
    parts.append(mat)

    # Grid lines on mat (subtle lighter green)
    for i in range(1, 6):
        gx = -MAT_W // 2 + i * (MAT_W // 6)
        parts.append(s3d.at(s3d.material(s3d.box(f"grid_v_{i}", 2, MAT_D - 20, 2), "plastic", color="#38a87a"), x=gx, z=MAT_H - 2))
    for i in range(1, 4):
        gy = -MAT_D // 2 + i * (MAT_D // 4)
        parts.append(s3d.at(s3d.material(s3d.box(f"grid_h_{i}", MAT_W - 20, 2, 2), "plastic", color="#38a87a"), y=gy, z=MAT_H - 2))

    # Acrylic quilting ruler
    ruler = s3d.at(s3d.material(s3d.box("quilting_ruler", RULER_W, RULER_D, RULER_H), "glass", color="#d8eef4"), x=60, y=20, z=MAT_H)
    parts.append(ruler)

    # Rotary cutter handle
    with s3d.facets(8):
        handle = s3d.at(s3d.material(s3d.cylinder("rotary_handle", 24, 110), "plastic", color="#ffca3a"), x=-140, y=-60, z=MAT_H + 12, ry=90)
        blade = s3d.at(s3d.material(s3d.cylinder("rotary_blade", 45, 6), "chrome", color="#d0d6dc"), x=-140, y=-60, z=MAT_H + 12, ry=90)
        parts.extend([handle, blade])

    return s3d.assembly("hobby_rotary_cutter_quilting_mat", *parts)
