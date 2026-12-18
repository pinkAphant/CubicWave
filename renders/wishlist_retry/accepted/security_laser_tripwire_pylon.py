"""Portable perimeter laser-tripwire emitter pylon with tripod base and three optical lenses."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
ORANGE = ("painted_metal", "#C65A24")
GLASS = ("glass", "#CDE4EA")
EMITTER = ("light", "#FF3828")

WIDTH = 340
DEPTH = 340
HEIGHT = 1180


def build():
    parts = []
    with s3d.facets(8):
        # Weighted tripod base seated at z=0
        base_ring = s3d.at(s3d.material(s3d.tube("tripod_base_ring", 340, 240, 44), *STEEL), z=0)
        base_hub = s3d.at(s3d.material(s3d.cylinder("tripod_center_hub", 140, 120), *STEEL), z=44)
        parts.extend([base_ring, base_hub])

        # Three angled tripod legs connecting base ring to center hub
        for i in range(3):
            leg = s3d.material(s3d.box(f"tripod_leg_{i}", 36, 140, 36), *STEEL)
            parts.append(s3d.at(leg, x=0, y=-110, z=40, rx=-24, rz=i * 120))

        # Armored orange housing (z=164..920)
        housing = s3d.at(s3d.material(s3d.box("pylon_housing", 220, 220, 756), *ORANGE), z=164)
        parts.append(housing)

        # Three stacked glass optical lenses + red emitter diodes on front (-Y)
        for i in range(3):
            lz = 320 + i * 220
            lens = s3d.at(s3d.material(s3d.cylinder(f"optical_lens_{i}", 110, 48), *GLASS), y=-108, z=lz, rx=90)
            diode = s3d.at(s3d.material(s3d.cylinder(f"emitter_diode_{i}", 44, 16), *EMITTER), y=-152, z=lz, rx=90)
            parts.extend([lens, diode])

        # Top sensor cap reaching z=1180
        cap = s3d.at(s3d.material(s3d.cone("pylon_sensor_cap", 240, 260, d2=40), *STEEL), z=920)
        parts.append(cap)

    return s3d.assembly("security_laser_tripwire_pylon", *parts)
