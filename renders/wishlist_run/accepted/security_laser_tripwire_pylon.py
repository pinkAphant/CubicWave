"""Portable perimeter laser-tripwire emitter pylon with tripod base and stacked lenses."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
ORANGE = ("painted_metal", "#C65A24")
GLASS = ("glass", "#CDE4EA")
EMITTER = ("light", "#FF3828")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("tripod_weighted_base", 340, 48), *STEEL), z=0)
        parts.append(base)
        for i, (lx, ly) in enumerate(((0, -120), (-104, 60), (104, 60))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 24, 220), *STEEL), x=lx, y=ly, z=48))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pylon_column", 120, 912), *STEEL), z=268))
    housing = s3d.at(s3d.material(s3d.box("armored_housing", 220, 220, 260), *ORANGE), z=820)
    parts.append(housing)
    with s3d.facets(8):
        for i, lz in enumerate((860, 930, 1000)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"optical_lens_{i}", 140, 24), *GLASS), y=-110, z=lz, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"emitter_diode_{i}", 48, 28), *EMITTER), y=-114, z=lz + 10, rx=90))
    return s3d.assembly("security_laser_tripwire_pylon", *parts)
