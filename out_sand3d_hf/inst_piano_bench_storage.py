"""Duet piano bench with tapered walnut legs, storage apron bay, and hinged tufted leather lid."""
import sand3d as s3d

WALNUT = ("walnut", "#5C391E")
LEATHER = ("leather", "#24262A")
BRASS = ("brass", "#C99E44")

W, D, H = 760, 360, 490


def build():
    parts = []
    leg_h = 334
    for idx, (lx, ly) in enumerate(((-330, -135), (330, -135), (-330, 135), (330, 135))):
        bot_rect = s3d.at(s3d.rect(32, 32), z=0)
        top_rect = s3d.at(s3d.rect(48, 48), z=leg_h)
        leg = s3d.loft(f"bench_leg_{idx+1}", bot_rect, top_rect)
        leg = s3d.at(s3d.material(leg, *WALNUT), x=lx, y=ly, z=0)
        parts.append(leg)

    # 96 mm deep walnut apron music box built from 5 clean boxes (low tri count)
    apron_floor = s3d.at(s3d.material(s3d.box("storage_bay_floor", 740, 340, 18), *WALNUT), z=330)
    apron_front = s3d.at(s3d.material(s3d.box("storage_apron_front", 740, 22, 78), *WALNUT), x=0, y=-159, z=348)
    apron_back = s3d.at(s3d.material(s3d.box("storage_apron_back", 740, 22, 78), *WALNUT), x=0, y=159, z=348)
    apron_left = s3d.at(s3d.material(s3d.box("storage_apron_left", 22, 296, 78), *WALNUT), x=-359, y=0, z=348)
    apron_right = s3d.at(s3d.material(s3d.box("storage_apron_right", 22, 296, 78), *WALNUT), x=359, y=0, z=348)
    parts.extend([apron_floor, apron_front, apron_left, apron_right, apron_back])

    hinge_l = s3d.at(s3d.material(s3d.box("hinge_plate_left", 32, 16, 14), *BRASS), x=-220, y=166, z=416)
    hinge_r = s3d.at(s3d.material(s3d.box("hinge_plate_right", 32, 16, 14), *BRASS), x=220, y=166, z=416)
    parts.extend([hinge_l, hinge_r])

    lid_frame = s3d.at(s3d.material(s3d.box("lid_wood_trim", 760, 360, 22), *WALNUT), z=426)
    cushion = s3d.at(s3d.material(s3d.box("leather_cushion_top", 748, 348, 42), *LEATHER), z=448)

    tuft_buttons = []
    for bx in (-220, 0, 220):
        for by in (-75, 75):
            btn = s3d.at(
                s3d.material(s3d.box(f"tuft_button_{bx}_{by}", 14, 14, 10), *LEATHER),
                x=bx, y=by, z=482,
            )
            tuft_buttons.append(btn)

    lid_group = s3d.group("bench_lid_group", lid_frame, cushion, *tuft_buttons)

    lid_hinge = s3d.joint(
        "bench_lid_hinge",
        lid_group,
        on=s3d.bbox(apron_back, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 82),
    )
    parts.append(lid_hinge)

    return s3d.assembly("inst_piano_bench_storage", *parts)
