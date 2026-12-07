"""Plush ruby velvet lounge settee with turned walnut legs, brass ferrules, curved backrest, and twin bolster cushions."""
import sand3d as s3d

VELVET = ("velvet", "#86172A")
WALNUT = ("walnut", "#57341E")
BRASS = ("brass", "#D5A64A")
FABRIC = ("fabric", "#B03246")

WIDTH = 1560
DEPTH = 760


def build():
    parts = []
    # Four turned walnut legs + brass ferrules at z=0..200
    with s3d.facets(8):
        for lx in (-660, 660):
            for ly in (-280, 280):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"settee_ferrule_{lx}_{ly}", 52, 36), *BRASS),
                        x=lx,
                        y=ly,
                        z=0,
                    )
                )
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"settee_leg_{lx}_{ly}", 46, 164), *WALNUT),
                        x=lx,
                        y=ly,
                        z=36,
                    )
                )

    # Walnut base apron frame at z=200..260
    parts.append(
        s3d.at(
            s3d.material(s3d.box("settee_walnut_apron", WIDTH, DEPTH, 60), *WALNUT),
            z=200,
        )
    )

    # Velvet seat deck + twin seat cushions at z=260..440
    parts.append(
        s3d.at(
            s3d.material(s3d.box("settee_seat_deck", WIDTH - 40, DEPTH - 40, 80), *VELVET),
            z=260,
        )
    )
    for cx in (-325, 325):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"seat_cushion_{cx}", 630, DEPTH - 260, 100), *VELVET),
                x=cx,
                y=-70,
                z=340,
            )
        )

    # Upholstered backrest at z=340..840, rear y=270 (w=1360 so X faces are offset 80mm from arms)
    parts.append(
        s3d.at(
            s3d.material(s3d.box("settee_backrest", WIDTH - 200, 160, 500), *VELVET),
            y=270,
            z=340,
        )
    )

    # Left and right scrolled armrests at z=348..640 (y=-350..210, overlapping backrest)
    for ax in (-710, 710):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"settee_arm_{ax}", 100, 560, 292), *VELVET),
                x=ax,
                y=-70,
                z=348,
            )
        )

    # Cylindrical pomegranate-rose bolster pillows at ends
    with s3d.facets(8):
        for bx in (-610, 610):
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"bolster_pillow_{bx}", 140, 440), *FABRIC),
                    x=bx,
                    y=0,
                    z=440,
                    rx=90,
                )
            )

    return s3d.assembly("pom_velvet_divan_settee", *parts)
