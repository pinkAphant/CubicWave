"""Heavy-duty studded rubber bar service spill mat seated flat at z=0."""
import sand3d as s3d

RUBBER = ("rubber", "#202327")
BADGE = ("plastic", "#C8A45A")


def build():
    parts = []
    # Base mat (440 x 280 x 10)
    mat_base = s3d.at(s3d.material(s3d.box("mat_base", 440, 280, 10), *RUBBER), z=0)
    parts.append(mat_base)

    # Raised perimeter border (460 x 300 x 14)
    border = s3d.at(s3d.material(s3d.box("mat_border", 460, 300, 14), *RUBBER), z=0)
    border_cut = s3d.at(s3d.box("border_cut", 420, 260, 20), z=-2)
    border = s3d.cut(border, border_cut)
    parts.append(border)

    # 12 raised rubber studs (20 x 20 x 4)
    for i in range(4):
        for j in range(3):
            sx = -150 + i * 100
            sy = -80 + j * 80
            stud = s3d.at(
                s3d.material(s3d.box(f"stud_{i}_{j}", 20, 20, 4), *RUBBER),
                x=sx,
                y=sy,
                z=10,
            )
            parts.append(stud)

    # Corner logo badge
    badge = s3d.at(s3d.material(s3d.box("logo_badge", 48, 48, 4), *BADGE), x=180, y=100, z=10)
    parts.append(badge)

    return s3d.assembly("bar_spill_mat_rubber", *parts)
