"""Carved brass-clad peacock festival armchair seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#4E2F1D")
BRASS = ("brass", "#D8A84E")
VELVET = ("velvet", "#6E2585")
EMERALD = ("glass", "#1F8A70")


def build():
    parts = []
    # Four walnut legs (60 x 60 x 420)
    for lx in (-300, 300):
        for ly in (-270, 270):
            parts.append(s3d.at(s3d.material(s3d.box(f"chair_leg_{lx}_{ly}", 60, 60, 420), *WALNUT), x=lx, y=ly, z=0))

    # Seat frame & velvet cushion
    seat_frame = s3d.at(s3d.material(s3d.box("seat_frame", 660, 620, 50), *WALNUT), z=420)
    cushion = s3d.at(s3d.material(s3d.box("velvet_cushion", 620, 580, 90), *VELVET), z=470)
    parts.extend([seat_frame, cushion])

    # Armrests
    for sx in (-310, 310):
        parts.append(s3d.at(s3d.material(s3d.box(f"armrest_{sx}", 56, 480, 44), *WALNUT), x=sx, y=-20, z=660))
        parts.append(s3d.at(s3d.material(s3d.box(f"arm_post_f_{sx}", 44, 44, 200), *WALNUT), x=sx, y=-240, z=460))
        parts.append(s3d.at(s3d.material(s3d.box(f"arm_post_b_{sx}", 44, 44, 200), *WALNUT), x=sx, y=240, z=460))

    # Backrest frame + fanned peacock-feather backrest slats
    parts.append(s3d.at(s3d.material(s3d.box("back_crest", 660, 56, 60), *BRASS), y=280, z=1320))
    for i in range(7):
        fx = -240 + i * 80
        fh = 760 + (3 - abs(i - 3)) * 40
        mat = EMERALD if i % 2 == 0 else BRASS
        parts.append(s3d.at(s3d.material(s3d.box(f"feather_slat_{i}", 48, 24, fh), *mat), x=fx, y=280, z=520))

    return s3d.assembly("wf_holi_peacock_throne_chair", *parts)
