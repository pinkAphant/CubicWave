"""Silver ice bucket with rosé champagne and dipped strawberries."""
import sand3d as s3d

CHROME = ("chrome", "#dce2e8")
SNOW = ("snow", "#eaf6fa")
ROSE = ("glass", "#f472b6")
CHOCOLATE = ("plastic", "#3b2314")
BERRY = ("plastic", "#dc2626")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cooler_foot", 220, 18), *CHROME), z=0))
        parts.append(s3d.at(s3d.material(s3d.tube("cooler_wall", 280, 252, 220), *CHROME), z=18))
        parts.append(s3d.at(s3d.material(s3d.torus("cooler_rim", 266, 14), *CHROME), z=238))
        parts.append(s3d.at(s3d.material(s3d.cylinder("snow_ice", 248, 100), *SNOW), z=18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rose_bottle_body", 82, 170), *ROSE), x=-48, z=118))
        parts.append(s3d.at(s3d.material(s3d.cone("rose_bottle_shoulder", 82, 48, d2=34), *ROSE), x=-48, z=288))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rose_bottle_neck", 34, 48), *ROSE), x=-48, z=336))
        parts.append(s3d.at(s3d.material(s3d.cylinder("berry_plate", 112, 12), *CHROME), x=62, z=118))
        for i, (x, y) in enumerate(((32, 62), (88, 62), (60, 32))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"dipped_strawberry_{i}", 34, 48, d2=8), *BERRY), x=x, y=y, z=130))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"chocolate_dip_{i}", 28, 18), *CHOCOLATE), x=x, y=y, z=160))
    return s3d.assembly("val_champagne_strawberries_ice", *parts)
