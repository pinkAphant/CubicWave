"""Wall-mounted chrome heated ladder towel warmer 560x110x1180mm, wall back +Y."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DD")


def build():
    parts = []
    with s3d.facets(10):
        for sx in (-264, 264):
            parts.append(s3d.at(s3d.material(s3d.cylinder(
                f"side_rail_{sx}", 32, 1180), *CHROME), x=sx, z=0))
    with s3d.facets(6):
        for sx in (-264, 264):
            for zz in (180, 1000):
                parts.append(s3d.at(s3d.material(s3d.cylinder(
                    f"wall_standoff_{sx}_{zz}", 20, 58), *CHROME),
                    x=sx, y=51, z=zz, rx=90))
                parts.append(s3d.at(s3d.material(s3d.cylinder(
                    f"wall_boss_{sx}_{zz}", 30, 18), *CHROME),
                    x=sx, y=69, z=zz, rx=90))
        zs = [90, 190, 290, 380, 480, 580, 670, 760, 850, 940]
        ys = [30, 30, 30, 0, 0, 0, -30, -30, -30, -30]
        for i, (zz, yy) in enumerate(zip(zs, ys)):
            half = 252 if yy == 0 else 240
            parts.append(s3d.material(s3d.wire(
                f"crossbar_{i:02d}", [(-half, yy, zz), (half, yy, zz)], 22), *CHROME))
            if yy != 0:
                for sx in (-1, 1):
                    parts.append(s3d.at(s3d.material(s3d.box(
                        f"bar_connector_{i:02d}_{sx}", 28, 52, 20), *CHROME),
                        x=sx * 250, y=yy / 2, z=zz))
        parts.append(s3d.material(s3d.wire(
            "switch_cap", [(-264, -30, 1030), (-264, -4, 1030)], 18), *CHROME))
    return s3d.assembly("towel_rack_heated_ladder", *parts)
