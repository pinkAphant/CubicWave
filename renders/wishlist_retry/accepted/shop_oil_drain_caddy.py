"""Rolling waste-oil drain funnel caddy with telescoping pipe and catch funnel."""
import sand3d as s3d

PLASTIC_RED = ("plastic", "#C82824")
STEEL = ("steel", "#CFD6DC")
RUBBER = ("rubber", "#222428")


def build():
    parts = []
    with s3d.facets(12):
        for i, (wx, wy) in enumerate(((-180, -180), (180, -180), (-180, 180), (180, 180))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"caddy_wheel_{i}", 76, 40), *RUBBER), x=wx, y=wy, z=38, rx=90))

    parts.append(s3d.at(s3d.material(s3d.box("caddy_base", 480, 480, 24), *PLASTIC_RED), z=68))
    parts.append(s3d.at(s3d.material(s3d.box("reservoir_tank", 420, 420, 560), *PLASTIC_RED), z=92))
    parts.append(s3d.at(s3d.material(s3d.box("tank_lid", 440, 440, 36), *PLASTIC_RED), z=652))

    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.tube("drain_pipe_lower", 48, 36, 620), *STEEL), z=688))
        parts.append(s3d.at(s3d.material(s3d.tube("drain_pipe_upper", 36, 24, 320), *STEEL), z=940))
        parts.append(s3d.at(s3d.material(s3d.cone("catch_funnel", 480, 180, d2=72), *PLASTIC_RED), z=1160))

    return s3d.assembly("shop_oil_drain_caddy", *parts)
