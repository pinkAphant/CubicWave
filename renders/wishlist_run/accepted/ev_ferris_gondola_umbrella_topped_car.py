"""Cheerful open tub gondola crowned by an octagonal striped parasol canopy."""
import sand3d as s3d

TUB = ("painted_metal", "#F0A820")
CANOPY = ("fabric", "#E03828")
CANOPY_ALT = ("fabric", "#F5F0E6")
POLE = ("chrome", "#D0D6DC")
BENCH = ("painted_metal", "#2A68A8")

WIDTH = 1420
DEPTH = 1240
HEIGHT = 2050


def build():
    parts = []
    # Open tub floor seated at z=0
    floor = s3d.at(s3d.material(s3d.box("gondola_tub_floor", WIDTH, DEPTH, 120), *TUB), z=0)
    parts.append(floor)

    # Four corner posts supporting the parasol
    for i, (px, py) in enumerate(((-620, -520), (620, -520), (-620, 520), (620, 520))):
        post = s3d.at(s3d.material(s3d.box(f"gondola_corner_post_{i}", 60, 60, 1680), *TUB), x=px, y=py, z=120)
        parts.append(post)

    # Side benches inside the tub
    for i, bx in enumerate((-560, 560)):
        bench = s3d.at(s3d.material(s3d.box(f"gondola_side_bench_{i}", 180, 1040, 420), *BENCH), x=bx, z=120)
        parts.append(bench)

    # Central chrome pole rising to z=2050
    with s3d.facets(8):
        pole = s3d.at(s3d.material(s3d.cylinder("parasol_center_pole", 64, 1820), *POLE), z=120)
        parts.append(pole)

        # Octagonal striped parasol canopy (z=1820..2050)
        with s3d.facets(8):
            canopy = s3d.at(s3d.material(s3d.cone("parasol_canopy", 1420, 230, d2=120), *CANOPY), z=1820)
            parts.append(canopy)
            finial = s3d.at(s3d.material(s3d.cone("parasol_finial", 120, 120, d2=20), *CANOPY_ALT), z=1930)
            parts.append(finial)

    return s3d.assembly("ev_ferris_gondola_umbrella_topped_car", *parts)
