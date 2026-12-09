"""Rust C12 emerald skin mixing table seated at z=0: deep emerald (#146b3a) and polished brass (#d4a843) apothecary mixing table with mortar bowl, glass flasks, and reagent shelf. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

EMERALD = ("painted_metal", "#146B3A")
BRASS = ("brass", "#D4A843")
GLASS = ("glass", "#BFE8DC")
BREW = ("light", "#42E89D")
STEEL = ("steel", "#343A40")

W, D, H = 700, 1050, 1300


def build():
    parts = []
    # Four brass legs + lower emerald shelf
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 48, 48, 820), *BRASS), x=sx * 300, y=sy * 475, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 620, 970, 32), *EMERALD), z=220))
    # Thick emerald worktop
    parts.append(s3d.at(s3d.material(s3d.box("worktop", W, D, 56), *EMERALD), z=820))
    # Brass mortar bowl (hollowed) + pestle
    with s3d.facets(8):
        mortar = s3d.cylinder("mortar_bowl", 180, 130)
        mortar = s3d.cut(mortar, s3d.at(s3d.cylinder("mortar_cavity", 130, 110), z=30))
        parts.append(s3d.at(s3d.material(mortar, *BRASS), x=-180, y=-260, z=876))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pestle", 34, 200), *BRASS), x=-180, y=-260, z=940, ry=25))
        # Boiling flask with glowing emerald brew
        flask = s3d.cylinder("flask_body", 150, 200)
        flask = s3d.shell(flask, 16, open="+Z")
        parts.append(s3d.at(s3d.material(flask, *GLASS), x=170, y=-240, z=876))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brew_fill", 118, 120), *BREW), x=170, y=-240, z=886))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flask_neck", 60, 90), *GLASS), x=170, y=-240, z=1076))
        # Reagent vial rack on the back edge
        parts.append(s3d.at(s3d.material(s3d.box("vial_rack", 420, 120, 30), *BRASS), y=420, z=876))
        for i in range(5):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"vial_{i}", 44, 150), *GLASS), x=-160 + i * 80, y=420, z=906))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"vial_brew_{i}", 30, 70), *BREW), x=-160 + i * 80, y=420, z=916))
    # Overhead brass reagent gantry reaching z=1300
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"gantry_post_{sx}", 36, 36, 424), *BRASS), x=sx * 300, y=420, z=876))
    parts.append(s3d.at(s3d.material(s3d.box("gantry_beam", 636, 44, 40), *BRASS), y=420, z=1260))
    return s3d.assembly("c12_emerald_mixing_table", *parts)
