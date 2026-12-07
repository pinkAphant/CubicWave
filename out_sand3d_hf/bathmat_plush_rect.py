"""bathmat_plush_rect — 780x500x22 mm plush ribbed cotton bathmat on latex backing."""
import sand3d as s3d

LATEX = ("rubber", "#DDD8CE")
COTTON = ("fabric", "#6D8B8E")


def build():
    # 12 mm non-slip latex backing
    backing = s3d.at(s3d.material(
        s3d.box("latex_backing", 780, 500, 12), *LATEX), z=0)
    parts = [backing]
    # raised perimeter border frame, z=12..22
    for x, y, w, d, tag in (
            (0, -222, 700, 32, "f"), (0, 222, 700, 32, "b"),
            (-362, 0, 32, 412, "l"), (362, 0, 32, 412, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"border_{tag}", w, d, 10), x=x, y=y, z=12), *COTTON))
    # five parallel wide plush ridges
    for i in range(5):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"plush_ridge_{i}", 680, 56, 10), y=-160 + i * 80, z=12), *COTTON))
    return s3d.assembly("bathmat_plush_rect", *parts)
