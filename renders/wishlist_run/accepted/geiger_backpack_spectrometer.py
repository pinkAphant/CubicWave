"""Ruggedized backpack isotope spectrometer pack with antenna and scintillator bulge."""
import sand3d as s3d

PLASTIC = ("plastic", "#4C583E")
FABRIC = ("fabric", "#3A3E32")
ALU = ("aluminium", "#969CA2")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    # Ribbed Pelican-style shell seated at z=0
    shell = s3d.at(s3d.material(s3d.box("pelican_shell", 300, 180, 380), *PLASTIC), y=20, z=0)
    parts.append(shell)
    for rz in (90, 190, 290):
        rib = s3d.at(s3d.material(s3d.box(f"shell_rib_{rz}", 316, 196, 18), *PLASTIC), y=20, z=rz)
        parts.append(rib)

    # Fabric shoulder harness straps on back (y = -70 .. -110)
    for sx in (-85, 85):
        strap = s3d.at(s3d.material(s3d.box(f"harness_strap_{sx}", 44, 40, 320), *FABRIC), x=sx, y=-90, z=60)
        parts.append(strap)
    hip_belt = s3d.at(s3d.material(s3d.box("hip_belt", 280, 36, 44), *FABRIC), y=-88, z=20)
    parts.append(hip_belt)

    # Top aluminium antenna stub (reaches z=480)
    with s3d.facets(8):
        ant_base = s3d.at(s3d.material(s3d.cylinder("antenna_base", 28, 40), *ALU), x=90, y=60, z=380)
        ant_rod = s3d.at(s3d.material(s3d.cylinder("antenna_rod", 10, 60), *ALU), x=90, y=60, z=420)
        parts.extend([ant_base, ant_rod])

        # Side scintillator bulge (reaches x=170 -> total width 340 mm)
        bulge = s3d.at(s3d.material(s3d.cylinder("scintillator_bulge", 110, 120), *STEEL), x=50, y=20, z=200, ry=90)
        parts.append(bulge)

    return s3d.assembly("geiger_backpack_spectrometer", *parts)
