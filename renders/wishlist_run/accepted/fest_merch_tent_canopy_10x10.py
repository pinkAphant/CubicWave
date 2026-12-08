"""Metric 2800x2800x2650 mm band merch pop-up festival tent with t-shirt grid seated at z=0:
steel scissor-frame canopy in velvet, rear wire-grid display wall hung with 6 band tees,
and a vinyl bin table."""
import sand3d as s3d

STEEL = ("steel", "#22252A")
VELVET = ("velvet", "#1E2226")
RED = ("velvet", "#DC2626")
BLUE = ("velvet", "#38BDF8")
CHROME = ("chrome", "#C8CDD4")


def build():
    parts = []
    # four corner posts
    for i, (x, y) in enumerate(((-1360, -1360), (1360, -1360), (-1360, 1360), (1360, 1360))):
        parts.append(s3d.at(s3d.material(s3d.box("canopy_post_%d" % i, 40, 40, 2400), *STEEL), x=x, y=y, z=0))
    # scissor-frame canopy: two crossed roof planes meeting at the ridge
    roof_l = s3d.at(s3d.material(s3d.box("canopy_roof_left", 1420, 2800, 24), *VELVET), x=-700, z=2400, ry=10)
    roof_r = s3d.at(s3d.material(s3d.box("canopy_roof_right", 1420, 2800, 24), *VELVET), x=700, z=2400, ry=-10)
    parts += [roof_l, roof_r]
    # rear wire-grid display wall
    parts.append(s3d.at(s3d.material(s3d.box("display_wall", 2680, 20, 2000), *STEEL), y=1360, z=200))
    for i, x in enumerate((-1200, -600, 0, 600, 1200)):
        parts.append(s3d.at(s3d.material(s3d.box("wall_bar_v_%d" % i, 16, 16, 2000), *CHROME), x=x, y=1344, z=200))
    for i, z in enumerate((500, 900, 1300, 1700)):
        parts.append(s3d.at(s3d.material(s3d.box("wall_bar_h_%d" % i, 2680, 16, 16), *CHROME), y=1344, z=z))
    # 6 hung band tees on the grid
    for i, (x, z, mat) in enumerate(((-900, 1500, RED), (-300, 1500, BLUE), (300, 1500, VELVET),
                                      (-900, 900, BLUE), (-300, 900, VELVET), (300, 900, RED))):
        parts.append(s3d.at(s3d.material(s3d.box("band_tee_%d" % i, 420, 14, 520), *mat), x=x, y=1330, z=z))
    # vinyl bin table
    parts.append(s3d.at(s3d.material(s3d.box("vinyl_table_top", 1200, 600, 40), *STEEL), x=0, y=-900, z=760))
    for i, (x, y) in enumerate(((-540, -1140), (540, -1140), (-540, -660), (540, -660))):
        parts.append(s3d.at(s3d.material(s3d.box("table_leg_%d" % i, 40, 40, 760), *STEEL), x=x, y=y, z=0))
    return s3d.assembly("fest_merch_tent_canopy_10x10", *parts)
