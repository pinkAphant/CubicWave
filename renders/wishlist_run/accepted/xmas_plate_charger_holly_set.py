"""Gold scalloped charger, dinner plate, folded napkin, and holly napkin ring."""
import sand3d as s3d

BRASS = ("brass", "#d4a843")
CERAMIC = ("ceramic", "#faf7f2")
VELVET = ("velvet", "#b82525")
GREEN = ("plastic", "#215732")
RED = ("plastic", "#c92525")


def build():
    parts = []
    with s3d.facets(8):
        charger = s3d.at(s3d.material(s3d.cylinder("scalloped_brass_charger", 320, 12), *BRASS), z=0)
        parts.append(charger)
        plate = s3d.at(s3d.material(s3d.cylinder("ceramic_dinner_plate", 270, 14), *CERAMIC), z=12)
        parts.append(plate)
    napkin = s3d.at(s3d.material(s3d.box("folded_velvet_napkin", 110, 190, 19), *VELVET), z=26)
    parts.append(napkin)
    with s3d.facets(8):
        ring = s3d.at(s3d.material(s3d.torus("green_berry_napkin_ring", 100, 12), *GREEN), z=26)
        parts.append(ring)
        for i, (x, y) in enumerate(((-24, 0), (0, 18), (24, 0))):
            berry = s3d.at(s3d.material(s3d.sphere(f"holly_berry_{i}", 18), *RED), x=x, y=y, z=38)
            parts.append(berry)
    return s3d.assembly("xmas_plate_charger_holly_set", *parts)
