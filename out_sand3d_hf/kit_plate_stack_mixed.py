"""kit_plate_stack_mixed — 4 cream dinner plates topped by 3 terracotta-rimmed salad plates."""
import sand3d as s3d

CREAM = ("ceramic", "#F4EFE4")
TERRA = ("ceramic", "#D97C54")


def build():
    parts = []
    with s3d.facets(12):
        for i in range(4):
            z0 = i * 16
            plate = s3d.at(s3d.cone(f"dinner_plate_{i}", 250, 20, d2=270), z=z0)
            parts.append(s3d.material(plate, *CREAM))
        for j in range(3):
            z0 = 64 + j * 14
            plate = s3d.at(s3d.cone(f"salad_plate_{j}", 200, 16, d2=210), z=z0)
            parts.append(s3d.material(plate, *CREAM))
    with s3d.facets(8):
        for j in (0, 1):
            z0 = 64 + j * 14
            band = s3d.at(s3d.tube(f"terracotta_rim_{j}", 216, 200, 8), z=z0 + 6)
            parts.append(s3d.material(band, *TERRA))
    return s3d.assembly("kit_plate_stack_mixed", *parts)
