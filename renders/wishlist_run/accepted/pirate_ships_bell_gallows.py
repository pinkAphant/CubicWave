"""Quarterdeck Ship's Bell Stand 620x460x1260 mm seated at z=0: oak arched timber belfry suspending a gleaming brass flared ship's bell with braided lanyard."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
BRASS = ("brass", "#E8BE48")
ROPE = ("fabric", "#C8A878")


def build():
    parts = []
    # Twin oak belfry posts + crossbeam
    for sx in (-270, 270):
        parts.append(s3d.at(s3d.material(s3d.box(f"belfry_post_{sx}", 60, 60, 1200), *OAK), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("belfry_crossbeam", 620, 60, 60), *OAK), z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("belfry_base", 620, 460, 40), *OAK), z=0))
    # Suspended flared brass ship's bell
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cone("ship_bell", 220, 240, d2=110), *BRASS), z=760))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bell_crown", 110, 40), *BRASS), z=1000))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bell_yoke", 24, 220), *OAK), z=1040, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bell_clapper", 36, 120), *BRASS), z=700))
    # Braided lanyard rope
    parts.append(s3d.at(s3d.material(s3d.cylinder("lanyard_rope", 16, 160), *ROPE), x=140, z=900))
    return s3d.assembly("pirate_ships_bell_gallows", *parts)
