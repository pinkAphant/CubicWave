"""Sleek racing broomstick on a brass tripod stand seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#D6A83A")
WALNUT = ("walnut", "#4E2A1A")
OAK = ("oak", "#9C7338")


def build():
    parts = []
    with s3d.facets(12):
        # Brass tripod rest seated at z=0
        for i, (lx, ly) in enumerate(((0, -110), (-95, 75), (95, 75))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 24, 120), *BRASS), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_hub", 110, 40), *BRASS), z=100))

        # Aerodynamic walnut tapered shaft (z=140..1220)
        shaft = s3d.material(s3d.cone("broom_shaft", 44, 1080, d2=28), *WALNUT)
        parts.append(s3d.at(shaft, z=140))

        # Brass footrest stirrups
        for i, sx in enumerate((-48, 48)):
            parts.append(s3d.at(s3d.material(s3d.box(f"stirrup_{i}", 16, 48, 16), *BRASS), x=sx, y=-10, z=220))

        # Tightly bound oak tail cone (z=1220..1440)
        tail = s3d.material(s3d.cone("oak_tail_cone", 28, 220, d2=140), *OAK)
        parts.append(s3d.at(tail, z=1220))

    return s3d.assembly("sd_witch_broom_racing_nimbus_gold", *parts)
