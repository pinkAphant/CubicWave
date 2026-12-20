"""Grand footed chrome champagne punch bowl with magnum bottle and rose petals."""
import sand3d as s3d

CHROME = ("chrome", "#C8D2DA")
GLASS = ("glass", "#D6EEF6")
GREEN_GLASS = ("glass", "#2A4E2E")
PETAL = ("plastic", "#D82848")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_foot", 260, 24), *CHROME), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_stem", 56, 100), *CHROME), z=24))
        parts.append(s3d.at(s3d.material(s3d.cone("punch_bowl_lower", 120, 120, d2=480), *CHROME), z=124))
        parts.append(s3d.at(s3d.material(s3d.cylinder("punch_liquid", 420, 80), *GLASS), z=204))
        parts.append(s3d.at(s3d.material(s3d.cylinder("magnum_champagne_bottle", 110, 200), *GREEN_GLASS), x=120, y=60, z=180))
        parts.append(s3d.at(s3d.material(s3d.cone("bottle_neck", 110, 40, d2=36), *GREEN_GLASS), x=120, y=60, z=380))
        parts.append(s3d.at(s3d.material(s3d.box("rose_petal_1", 42, 32, 10), *PETAL), x=-110, y=-40, z=284))
        parts.append(s3d.at(s3d.material(s3d.box("rose_petal_2", 42, 32, 10), *PETAL), x=-40, y=90, z=284))
        parts.append(s3d.at(s3d.material(s3d.box("rose_petal_3", 42, 32, 10), *PETAL), x=20, y=-90, z=284))
    return s3d.assembly("sd_champagne_bucket_double_magnum_punch", *parts)
