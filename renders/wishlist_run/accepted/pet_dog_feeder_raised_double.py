"""Elevated bamboo double-bowl dog feeding station with kibble and water."""
import sand3d as s3d

OAK = ("oak", "#C6935A")
CHROME = ("chrome", "#DCE2E8")
KIBBLE = ("bark", "#6E4427")
WATER = ("water", "#B8ECFA")


def build():
    parts = []
    # Four angled oak legs (z=0..160)
    with s3d.facets(8):
        for lx in (-190, 190):
            for ly in (-70, 70):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{lx}_{ly}", 28, 160), *OAK), x=lx, y=ly, z=0))

    # Oak feeding deck (z=160..180)
    deck = s3d.at(s3d.material(s3d.box("feeder_deck", 480, 240, 20), *OAK), z=160)
    parts.append(deck)

    # Two recessed chrome stainless bowls (z=180..210)
    with s3d.facets(8):
        for bx in (-120, 120):
            bowl = s3d.at(s3d.material(s3d.cylinder(f"bowl_{bx}", 160, 30), *CHROME), x=bx, z=180)
            parts.append(bowl)

    # Kibble in left bowl, water in right bowl (z=200..210)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("kibble_fill", 140, 10), *KIBBLE), x=-120, z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("water_fill", 140, 10), *WATER), x=120, z=200))

    return s3d.assembly("pet_dog_feeder_raised_double", *parts)
