"""Enclosed spherical bubble-pod ferris gondola with gimbal ring and bench."""
import sand3d as s3d

GLASS = ("glass", "#9ED4EB")
ALU = ("aluminium", "#C4CCD4")
STEEL = ("steel", "#343A40")
BENCH = ("painted_metal", "#2A9D8F")


def build():
    parts = []
    with s3d.facets(12):
        # Lower gimbal ring seated at z=0
        ring = s3d.at(
            s3d.material(s3d.torus("gimbal_ring", 1550, 44), *ALU),
            z=22,
        )
        # Central suspension stem connecting ring to cabin
        stem = s3d.at(
            s3d.material(s3d.cylinder("suspension_stem", 64, 320), *STEEL),
            z=22,
        )
        # Faceted spherical glass passenger cabin
        pod = s3d.at(
            s3d.material(s3d.sphere("glass_cabin", 1280), *GLASS),
            z=320,
        )
        parts.extend([ring, stem, pod])

    # Perimeter bench seat inside cabin
    bench = s3d.at(
        s3d.material(s3d.box("perimeter_bench", 920, 320, 120), *BENCH),
        y=220,
        z=420,
    )
    parts.append(bench)

    return s3d.assembly("ev_ferris_gondola_enclosed_bubble_pod", *parts)
