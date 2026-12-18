"""Raised 4x4 wading snorkel intake with contoured A-pillar duct and louvered ram head."""
import sand3d as s3d

PLASTIC = ("plastic", "#242628")
RUBBER = ("rubber", "#181A1C")


def build():
    parts = []
    # Base mounting flange seated at z=0
    flange = s3d.at(s3d.material(s3d.box("snorkel_base_flange", 180, 480, 24), *PLASTIC), x=0, y=0, z=0)
    parts.append(flange)

    # Contoured A-pillar duct pipe (z=24..940)
    with s3d.facets(10):
        duct = s3d.at(s3d.material(s3d.cylinder("snorkel_duct", 110, 916), *PLASTIC), x=0, y=0, z=24)
        parts.append(duct)

        # Forward-facing ram head (z=940..1140)
        ram_head = s3d.at(s3d.material(s3d.box("snorkel_ram_head", 180, 240, 200), *PLASTIC), x=0, y=-120, z=940)
        parts.append(ram_head)

    # 4 forward-facing intake louvers on -Y face of ram head
    for i in range(4):
        louver = s3d.at(
            s3d.material(s3d.box(f"snorkel_louver_{i}", 140, 24, 18), *RUBBER),
            x=0,
            y=-232,
            z=970 + i * 42,
        )
        parts.append(louver)

    return s3d.assembly("mod_4x4_snorkel_intake", *parts)
