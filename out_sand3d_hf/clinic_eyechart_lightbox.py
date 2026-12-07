"""Wall-mounted illuminated clinic Snellen eye-exam light box (340x110x680mm)."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
LIGHT = ("light", "#F8FCFF")
DARK = ("plastic", "#1A1D20")
GREEN = ("plastic", "#2E8B57")
RED = ("plastic", "#C9342B")


def build():
    housing = s3d.at(s3d.material(s3d.chamfer(s3d.box("lightbox_housing", 340, 100, 680), 4), *ALU), x=0, y=5, z=0)
    diffuser = s3d.at(s3d.material(s3d.box("frosted_diffuser", 290, 16, 630), *LIGHT), x=0, y=-44, z=25)
    parts = [housing, diffuser]

    # 7 descending rows of geometric optotype bars
    row_specs = [
        (560, 60, 44, [0]),
        (485, 44, 34, [-55, 55]),
        (415, 34, 26, [-75, 0, 75]),
        (350, 28, 22, [-90, -30, 30, 90]),
        (290, 22, 18, [-95, -48, 0, 48, 95]),
        (235, 18, 14, [-100, -50, 0, 50, 100]),
        (185, 14, 12, [-100, -60, -20, 20, 60, 100]),
    ]
    for r_idx, (rz, bw, bh, xs) in enumerate(row_specs):
        for c_idx, bx in enumerate(xs):
            bar = s3d.at(
                s3d.material(s3d.box(f"optotype_{r_idx}_{c_idx}", bw, 10, bh), *DARK),
                x=bx,
                y=-50,
                z=rz,
            )
            parts.append(bar)

    # Green and red horizontal calibration bars
    green_bar = s3d.at(s3d.material(s3d.box("calibration_bar_green", 220, 10, 18), *GREEN), x=0, y=-50, z=110)
    red_bar = s3d.at(s3d.material(s3d.box("calibration_bar_red", 220, 10, 18), *RED), x=0, y=-50, z=66)
    parts.extend([green_bar, red_bar])

    return s3d.assembly("clinic_eyechart_lightbox", *parts)
