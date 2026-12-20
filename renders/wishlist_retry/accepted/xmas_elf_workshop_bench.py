"""Painted elf toy-making workbench with mallet, paint pots, and wooden duck."""
import sand3d as s3d

OAK = ("oak", "#8B5A2B")
GREEN = ("painted_metal", "#15803D")
RED = ("painted_metal", "#C92A2A")
BRASS = ("brass", "#D8A84E")
BLUE = ("painted_metal", "#2B6CB0")
YELLOW = ("painted_metal", "#E8B923")

W, D, H = 1100, 560, 940


def build():
    parts = []
    # Four oak peg legs seated at z=0
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-490, -220), (490, -220), (-490, 220), (490, 220))):
            leg = s3d.at(s3d.material(s3d.cylinder(f"bench_leg_{i}", 56, 760), *OAK), x=lx, y=ly, z=0)
            parts.append(leg)

    # Lower green shelf & red cross apron
    lower_shelf = s3d.at(s3d.material(s3d.box("lower_shelf", 980, 440, 28), *GREEN), z=220)
    apron_front = s3d.at(s3d.material(s3d.box("apron_front", 980, 24, 120), *RED), y=-268, z=640)
    parts.extend([lower_shelf, apron_front])

    # Thick oak worktop (z=760..820)
    top = s3d.at(s3d.material(s3d.box("oak_worktop", W, D, 60), *OAK), z=760)
    parts.append(top)

    # Toy mallet resting on worktop
    with s3d.facets(8):
        mallet_handle = s3d.at(s3d.material(s3d.cylinder("mallet_handle", 24, 220), *OAK), x=-380, y=-60, z=820, ry=90)
        mallet_head = s3d.at(s3d.material(s3d.cylinder("mallet_head", 76, 130), *RED), x=-180, y=-125, z=858, rx=-90)
        parts.extend([mallet_handle, mallet_head])

    # Three paint pots (green, red, blue)
    for i, (px, mat) in enumerate(((20, GREEN), (130, RED), (240, BLUE))):
        with s3d.facets(8):
            pot = s3d.at(s3d.material(s3d.cylinder(f"paint_pot_{i}", 72, 90), *mat), x=px, y=140, z=820)
            parts.append(pot)

    # Half-built wooden duck on right side
    with s3d.facets(8):
        duck_body = s3d.at(s3d.material(s3d.sphere("duck_body", 130), *YELLOW), x=360, y=-20, z=820)
        duck_head = s3d.at(s3d.material(s3d.sphere("duck_head", 86), *YELLOW), x=360, y=-60, z=900)
        duck_beak = s3d.at(s3d.material(s3d.cone("duck_beak", 34, 40, d2=8), *RED), x=360, y=-95, z=936, rx=90)
        parts.extend([duck_body, duck_head, duck_beak])

    return s3d.assembly("xmas_elf_workshop_bench", *parts)
