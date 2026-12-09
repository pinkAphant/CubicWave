"""Drop-through downhill longboard with reverse-kingpin trucks and orange wheels."""
import sand3d as s3d

WALNUT = ("walnut", "#6E4226")
BIRCH = ("birch", "#D8C298")
ALU = ("aluminium", "#C4CCD2")
ORANGE = ("plastic", "#E86824")
RUBBER = ("rubber", "#222428")

W, L = 250, 1080


def build():
    parts = []
    # Walnut and birch laminated drop-through deck seated at z=0
    deck_walnut = s3d.at(s3d.material(s3d.box("deck_walnut", W, L, 12), *WALNUT), z=0)
    deck_birch = s3d.at(s3d.material(s3d.box("deck_birch", W - 8, L - 8, 12), *BIRCH), z=12)
    parts.extend([deck_walnut, deck_birch])

    # Cutout truck mounts & reverse-kingpin aluminium trucks
    with s3d.facets(8):
        for sy in (-1, 1):
            baseplate = s3d.at(s3d.material(s3d.box(f"truck_baseplate_{sy}", 72, 90, 12), *ALU), y=sy * 340, z=24)
            hanger = s3d.at(s3d.material(s3d.cylinder(f"truck_hanger_{sy}", 24, 210), *ALU), x=-105, y=sy * 340, z=42, ry=90)
            axle = s3d.at(s3d.material(s3d.cylinder(f"truck_axle_{sy}", 10, 250), *ALU), x=-125, y=sy * 340, z=42, ry=90)
            parts.extend([baseplate, hanger, axle])

            for sx in (-1, 1):
                wheel = s3d.at(s3d.material(s3d.cylinder(f"wheel_{sy}_{sx}", 68, 42), *ORANGE), x=sx * 103, y=sy * 340, z=42, ry=90)
                parts.append(wheel)

    return s3d.assembly("skate_longboard_cruiser", *parts)
