"""Rolling waste-oil drain funnel caddy with telescoping steel pipe and catch funnel."""
import sand3d as s3d

PLASTIC = ("plastic", "#C82824")
STEEL = ("steel", "#CFD6DC")
RUBBER = ("rubber", "#222428")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 64, 36), *RUBBER), x=sx * 170, y=sy * 170, z=0))

    tank = s3d.chamfer(s3d.material(s3d.box("reservoir_tank", 420, 420, 620), *PLASTIC), 24)
    parts.append(s3d.at(tank, z=36))

    with s3d.facets(12):
        pipe = s3d.material(s3d.cylinder("drain_pipe", 48, 520), *STEEL)
        parts.append(s3d.at(pipe, x=120, y=120, z=656))

    funnel = s3d.at(s3d.material(s3d.cone("catch_funnel", 120, 160, d2=420), *STEEL), x=120, y=120, z=1180)
    parts.append(funnel)

    return s3d.assembly("shop_oil_drain_caddy", *parts)
