"""Elven Silver Jewelry Casket 580x380x340 mm seated at z=0: filigree chrome domed box on four curved claw feet with a glowing moonstone clasp."""
import sand3d as s3d

SILVER = ("chrome", "#DCE4EC")
MOON = ("light", "#58E8FF")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-220, 220):
            for sy in (-130, 130):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"claw_foot_{sx}_{sy}", 44, 60), *SILVER), x=sx, y=sy, z=0))
    body = s3d.at(s3d.material(s3d.box("casket_body", 580, 380, 200), *SILVER), z=60)
    parts.append(body)
    lid = s3d.at(s3d.material(s3d.wedge("casket_lid", 580, 380, 80, top=120), *SILVER), z=260)
    parts.append(lid)
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.sphere("moonstone_clasp", 60), *MOON), y=-190, z=200))
    return s3d.assembly("treasure_elven_silver_casket", *parts)
