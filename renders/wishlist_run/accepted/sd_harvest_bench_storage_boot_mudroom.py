"""Autumn mudroom storage bench with hinged oak seat lid and brass coat hooks."""
import sand3d as s3d

SAGE = ("pine", "#5E684A")
OAK = ("oak", "#7D5432")
BRASS = ("brass", "#C99A3B")

W, D, H = 1280, 460, 720


def build():
    parts = []
    # Sage-painted paneled chest (1240 x 420 x 640 at z=0..640)
    chest_outer = s3d.at(s3d.box("chest_outer", 1240, 420, 640), z=0)
    chest_cav = s3d.at(s3d.box("chest_cav", 1160, 360, 560), z=40)
    chest = s3d.cut(chest_outer, chest_cav)
    parts.append(s3d.material(chest, *SAGE))

    # Hinged oak seat lid (1280 x 460 x 80 at z=640..720)
    lid = s3d.at(s3d.box("oak_seat_lid", 1280, 460, 80), z=640)
    lid = s3d.chamfer(lid, 8)
    lid = s3d.material(lid, *OAK)
    s3d.joint(
        "bench_lid_hinge",
        lid,
        on=s3d.bbox(chest, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 90),
    )
    parts.append(lid)

    # Side brass coat hooks on -X end
    with s3d.facets(6):
        for i, hy in enumerate((-120, 0, 120)):
            hook = s3d.at(
                s3d.material(s3d.cylinder(f"brass_hook_{i}", 24, 48), *BRASS),
                x=-640,
                y=hy,
                z=420,
                ry=90,
            )
            parts.append(hook)

    return s3d.assembly("sd_harvest_bench_storage_boot_mudroom", *parts)
