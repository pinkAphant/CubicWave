"""Outdoor propane seafood-and-corn boil burner with 20 lb tank and stockpot."""
import sand3d as s3d

STEEL = ("steel", "#24272C")
TANK = ("plastic", "#EAE6EC")
POT = ("aluminium", "#C4CCD4")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-180, -180), (180, -180), (-180, 180), (180, 180))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{i}", 24, 560), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("burner_ring", 220, 40), *STEEL), z=560))
        parts.append(s3d.at(s3d.material(s3d.cylinder("propane_tank", 240, 420), *TANK), x=120, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stockpot", 420, 260), *POT), z=600))
    return s3d.assembly("sd_corn_roaster_propane_crab_boil_pot", *parts)
