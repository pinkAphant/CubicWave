"""Industrial waste-oil centrifuge separator with spinning bowl and twin spouts."""
import sand3d as s3d

STEEL = ("steel", "#484C52")
BOWL = ("brushed_steel", "#969CA2")
MOTOR = ("painted_metal", "#2E5878")
BRASS = ("brass", "#C49A42")

W, D, H = 780, 780, 980


def build():
    parts = []
    with s3d.facets(18):
        # Heavy three-foot cast base at z=0..120
        base = s3d.at(s3d.material(s3d.cylinder("centrifuge_base", 780, 120), *STEEL), z=0)
        parts.append(base)

        # Cylindrical spinning bowl housing (z=120..760)
        bowl = s3d.at(s3d.material(s3d.cylinder("spinning_bowl_housing", 560, 640), *BOWL), z=120)
        parts.append(bowl)

        # Clamped lid (z=760..820) + top motor cap (z=820..980)
        lid = s3d.at(s3d.material(s3d.cylinder("bowl_clamp_lid", 600, 60), *STEEL), z=760)
        top_motor = s3d.at(s3d.material(s3d.cylinder("top_motor_cap", 320, 160), *MOTOR), z=820)
        parts.extend([lid, top_motor])

        # Side motor housing (offset in Y so it stays within 780 mm)
        side_motor = s3d.at(
            s3d.material(s3d.box("side_motor_housing", 220, 220, 320), *MOTOR),
            x=280, y=-120, z=240,
        )
        parts.append(side_motor)

        # Twin brass outlet spouts
        for sx in (-1, 1):
            spout = s3d.at(
                s3d.material(s3d.cylinder(f"outlet_spout_{sx}", 48, 180), *BRASS),
                x=sx * 220, y=-220, z=220, rx=90,
            )
            parts.append(spout)

    return s3d.assembly("recycler_centrifuge_sludge_unit", *parts)
