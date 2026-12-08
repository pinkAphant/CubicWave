"""Conical industrial dust cyclone separator on tripod legs seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#5C4030")
CYCLONE = ("painted_metal", "#2E5A88")
BUCKET = ("painted_metal", "#4A525A")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(3):
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_leg_{i}", 44, 1020), *STEEL),
                x=0,
                y=260,
                z=0,
                rx=-14,
                rz=i * 120,
            )
            parts.append(leg)

        cradle = s3d.at(s3d.material(s3d.tube("stand_cradle_ring", 520, 440, 60), *STEEL), z=920)
        parts.append(cradle)

        cone = s3d.at(s3d.material(s3d.cone("cyclone_cone", 520, 620, d2=140), *CYCLONE), z=320)
        bucket = s3d.at(s3d.material(s3d.cylinder("catch_bucket", 180, 320), *BUCKET), z=0)
        top_drum = s3d.at(s3d.material(s3d.cylinder("top_drum", 180, 260), *CYCLONE), z=940)
        inlet = s3d.at(s3d.material(s3d.box("tangential_inlet_duct", 120, 320, 160), *STEEL), x=220, z=720)
        parts.extend([cone, bucket, top_drum, inlet])

    return s3d.assembly("airlock_dust_cyclone_sep", *parts)
