"""Wall/floor rack of rubber wheel chocks seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Carrier frame: two side uprights + top crossbar + bottom tray
    for sx in (-220, 220):
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_{sx}", 40, 320, 440), *STEEL), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_bar", 480, 40, 40), *STEEL), z=400))
    parts.append(s3d.at(s3d.material(s3d.box("bottom_tray", 480, 320, 24), *STEEL), z=0))
    # Two ribbed wedge chocks seated on the tray
    for i, cx in enumerate((-110, 110)):
        chock = s3d.at(s3d.material(s3d.wedge(f"chock_{i}", 160, 220, 120), *RUBBER), x=cx, z=24)
        parts.append(chock)
        for j in range(3):
            parts.append(s3d.at(s3d.material(s3d.box(f"rib_{i}_{j}", 140, 16, 16), *RUBBER), x=cx, y=-60 + j * 60, z=100))
        with s3d.facets(8):
            parts.append(s3d.at(s3d.material(s3d.torus(f"handle_{i}", 60, 12), *CHROME), x=cx, y=110, z=140, rx=90))
    return s3d.assembly("bench_alignment_wheel_chock_rack", *parts)
