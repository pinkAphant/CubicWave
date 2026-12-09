"""Giant painted wooden Dutch clog tulip planter seated at z=0."""
import sand3d as s3d

PINE = ("pine", "#F5C518")
BLUE = ("painted_metal", "#1D4E89")
RED = ("painted_metal", "#D62828")
SOIL = ("soil", "#3E2723")
LEAF = ("leaf", "#2E7D32")


def build():
    parts = []
    # Hollowed wooden clog shoe planter (380 x 620 x 320 mm)
    shoe_outer = s3d.at(s3d.chamfer(s3d.box("clog_shoe_outer", 380, 620, 220), 24), z=0)
    shoe_cav = s3d.at(s3d.box("clog_shoe_cav", 320, 540, 180), z=50)
    shoe = s3d.cut(shoe_outer, shoe_cav)
    parts.append(s3d.material(shoe, *PINE))

    # Soil bed inside planter
    soil_bed = s3d.at(s3d.box("soil_bed", 310, 530, 40), z=50)
    parts.append(s3d.material(soil_bed, *SOIL))

    # Blue windmill motif relief on side of clog
    for sx in (-186, 186):
        windmill = s3d.at(s3d.box(f"windmill_motif_{sx}", 12, 120, 120), x=sx, y=-40, z=60)
        parts.append(s3d.material(windmill, *BLUE))

    # Blooming red tulips rising to z=320
    with s3d.facets(6):
        for i, (tx, ty) in enumerate(((-80, -140), (0, -40), (80, 60), (-60, 160), (70, -180))):
            stem = s3d.at(s3d.cylinder(f"tulip_stem_{i}", 16, 180), x=tx, y=ty, z=90)
            parts.append(s3d.material(stem, *LEAF))
            bud = s3d.at(s3d.cone(f"tulip_bud_{i}", 56, 70, d2=24), x=tx, y=ty, z=250)
            parts.append(s3d.material(bud, *RED))

    return s3d.assembly("wf_euro_dutch_clog_planter", *parts)
