"""Capoeira berimbau musical bow on wooden stand seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
GOURD = ("walnut", "#5E3820")
BASKET = ("pine", "#C89B5E")
STICK = ("birch", "#D4B07E")
STAND = ("oak", "#6B4226")


def build():
    parts = []
    with s3d.facets(8):
        # Wooden display stand seated at z=0
        stand_base = s3d.at(s3d.material(s3d.cylinder("berimbau_stand_base", 180, 24), *STAND), x=0, y=0, z=0)
        stand_post = s3d.at(s3d.material(s3d.cylinder("berimbau_stand_post", 36, 120), *STAND), x=0, y=0, z=24)
        parts.extend([stand_base, stand_post])

        # Curved verga bow (340 mm tall)
        verga = s3d.at(s3d.material(s3d.cylinder("berimbau_verga", 22, 340), *OAK), x=0, y=0, z=144)
        parts.append(verga)

        # Gourd resonator (cabaça)
        gourd = s3d.at(s3d.material(s3d.sphere("berimbau_gourd", 140), *GOURD), x=0, y=0, z=144)
        parts.append(gourd)

        # Caxixi rattle basket
        caxixi = s3d.at(s3d.material(s3d.cone("berimbau_caxixi", 64, 76, d2=36), *BASKET), x=0, y=0, z=284)
        parts.append(caxixi)

        # Birch striking stick (vareta)
        stick = s3d.at(s3d.material(s3d.cylinder("berimbau_vareta", 14, 260), *STICK), x=0, y=0, z=484)
        parts.append(stick)

    return s3d.assembly("wf_carnival_brazilian_berimbau", *parts)
