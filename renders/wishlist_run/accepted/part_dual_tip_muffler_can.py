"""part_dual_tip_muffler_can — 340x680x220 mm stainless performance muffler with twin burnt tips."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CCD2")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    with s3d.facets(12):
        # oval chamber body (340 x 460 x 220)
        body = s3d.at(s3d.material(s3d.extrude("muffler_body", s3d.ellipse(340, 460), 220), *STEEL), z=0)
        parts.append(body)
        # inlet pipe flange on the -Y end
        flange = s3d.at(s3d.material(s3d.cylinder("inlet_flange", 120, 24), *STEEL), y=-230, z=110, rx=90)
        parts.append(flange)
        # twin burnt-tip chrome outlets on the +Y end
        for sx in (-1, 1):
            tip = s3d.at(s3d.material(s3d.cylinder(f"burnt_tip_{sx}", 90, 120), *CHROME),
                         x=sx * 85, y=230, z=110, rx=-90)
            parts.append(tip)
    return s3d.assembly("part_dual_tip_muffler_can", *parts)
