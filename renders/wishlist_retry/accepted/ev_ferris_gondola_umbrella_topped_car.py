"""Cheerful open tub gondola crowned by an octagonal striped parasol canopy."""
import sand3d as s3d

TUB = ("painted_metal", "#f0a820")
CANOPY = ("fabric", "#e03828")
CANOPY_ALT = ("fabric", "#f8f4ec")
POLE = ("chrome", "#d8dee6")
BENCH = ("painted_metal", "#2a68b0")

WIDTH = 1420
DEPTH = 1240
HEIGHT = 2050


def build():
    parts = []
    # Open tub floor and side walls seated at z=0
    floor = s3d.at(s3d.material(s3d.box("gondola_tub_floor", WIDTH, DEPTH, 120), *TUB), z=0)
    wall_l = s3d.at(s3d.material(s3d.box("gondola_wall_l", 120, DEPTH, 560), *TUB), x=-(WIDTH // 2 - 60), z=120)
    wall_r = s3d.at(s3d.material(s3d.box("gondola_wall_r", 120, DEPTH, 560), *TUB), x=(WIDTH // 2 - 60), z=120)
    wall_f = s3d.at(s3d.material(s3d.box("gondola_wall_f", WIDTH - 240, 120, 560), *TUB), y=-(DEPTH // 2 - 60), z=120)
    wall_b = s3d.at(s3d.material(s3d.box("gondola_wall_b", WIDTH - 240, 120, 560), *TUB), y=(DEPTH // 2 - 60), z=120)
    bench = s3d.at(s3d.material(s3d.box("gondola_bench_seat", WIDTH - 240, 320, 80), *BENCH), y=320, z=420)
    parts.extend([floor, wall_l, wall_r, wall_f, wall_b, bench])

    # Central pole rising from tub floor to parasol canopy
    with s3d.facets(12):
        pole = s3d.at(s3d.material(s3d.cylinder("parasol_center_pole", 80, 1520), *POLE), z=120)
        # Octagonal striped parasol canopy (z=1640..1840) + finial reaching z=2050
        canopy = s3d.at(s3d.material(s3d.cylinder("parasol_canopy", 1420, 200), *CANOPY), z=1640)
        finial = s3d.at(s3d.material(s3d.cylinder("parasol_finial", 120, 210), *CANOPY_ALT), z=1840)
        parts.extend([pole, canopy, finial])

    return s3d.assembly("ev_ferris_gondola_umbrella_topped_car", *parts)
