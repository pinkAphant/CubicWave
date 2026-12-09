"""Oak barrel harvest pub table with two ceramic cider mugs."""
import sand3d as s3d

OAK = ("oak", "#6E4628")
WALNUT = ("walnut", "#4E301C")
IRON = ("steel", "#34383E")
CERAMIC = ("ceramic", "#E6DEC8")
CIDER = ("water", "#B8641E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_foot", 520, 40), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_belly", 620, 720), *OAK), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_top", 520, 40), *OAK), z=760))
        parts.append(s3d.at(s3d.material(s3d.cylinder("iron_band_low", 636, 30), *IRON), z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("iron_band_high", 636, 30), *IRON), z=620))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plank_tabletop", 780, 40), *WALNUT), z=800))
        for i, (mx, my) in enumerate(((-140, -60), (140, 60))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cider_mug_{i}", 90, 120), *CERAMIC), x=mx, y=my, z=840))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cider_fill_{i}", 74, 12), *CIDER), x=mx, y=my, z=948))
    return s3d.assembly("sd_cider_barrel_bar_table_half_cask", *parts)
