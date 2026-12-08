"""Waist-high stainless tripod security turnstile gate seated at z=0."""
import sand3d as s3d

STEEL = ("brushed_steel", "#9EA4AA")
CHROME = ("chrome", "#CFD6DC")
GREEN = ("light", "#44DD66")


def build():
    parts = []
    # Angled pedestal cabinet (480 x 480 x 920)
    ped = s3d.at(s3d.material(s3d.box("turnstile_pedestal", 480, 480, 920), *STEEL), z=0)
    parts.append(ped)

    # Top card-reader pad with glowing green light
    reader = s3d.at(s3d.material(s3d.box("card_reader_pad", 220, 220, 60), *GREEN), x=0, y=0, z=920)
    parts.append(reader)

    # Three rotating chrome barrier arms radiating from the pedestal
    with s3d.facets(8):
        for i, (ax, ay, az, rx, ry) in enumerate((
            (0, -240, 760, 90, 0),
            (240, 0, 760, 0, 90),
            (-240, 0, 760, 0, -90),
        )):
            arm = s3d.material(s3d.cylinder(f"tripod_arm_{i}", 36, 420), *CHROME)
            parts.append(s3d.at(arm, x=ax, y=ay, z=az, rx=rx, ry=ry))

    return s3d.assembly("security_turnstile_tripod", *parts)
