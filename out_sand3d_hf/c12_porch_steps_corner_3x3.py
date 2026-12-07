"""Five mitered L-shaped timber courses wrapping a raised corner porch."""
import sand3d as s3d

W, D, H = 3000, 3000, 750
RISE, GOING = 150, 280
PINE = ("pine", "#b88c5a")


def build():
    parts = []
    for i in range(5):
        outer = -1500 + GOING * i
        inner = outer + GOING
        profile = ([(outer, outer), (1500, outer), (1500, 1500), (outer, 1500)] if i == 4 else
                   [(outer, outer), (inner, outer), (inner, inner),
                    (1500, inner), (1500, 1500), (outer, 1500)])
        tread = s3d.extrude(f"corner_mitered_tread_course_{i + 1}", s3d.poly(profile), RISE)
        parts.append(s3d.material(s3d.at(tread, z=RISE * i), *PINE))
    parts[-1].name = "corner_porch_deck_and_top_tread"
    return s3d.assembly("c12_porch_steps_corner_3x3", *parts)
