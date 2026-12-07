"""kit_plate_stack_4 — neat stack of 4 chunky 270 mm dinner plates with alternating rim bands."""
import sand3d as s3d

CREAM = ("ceramic", "#F5F2EB")
BLUE = ("ceramic", "#CFE0EA")


def build():
    parts = []
    with s3d.facets(12):
        for i in range(4):
            z0 = i * 18
            plate = s3d.at(s3d.cone(f"dinner_plate_{i}", 250, 20, d2=270), z=z0)
            parts.append(s3d.material(plate, *CREAM))
    with s3d.facets(8):
        for i in (0, 1):
            z0 = i * 18
            band_mat = BLUE if i % 2 == 1 else CREAM
            band = s3d.at(s3d.tube(f"rim_band_{i}", 272, 256, 8), z=z0 + 13)
            parts.append(s3d.material(band, *band_mat))
    return s3d.assembly("kit_plate_stack_4", *parts)
