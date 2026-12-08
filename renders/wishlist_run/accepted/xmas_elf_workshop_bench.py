"""Painted elf toy-making workbench with wooden toys at z=0 (1100x560x940 mm)."""
import sand3d as s3d

OAK = ("oak", "#8B5A2B")
GREEN = ("painted_metal", "#15803D")
RED = ("painted_metal", "#C92A2A")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Four oak peg legs seated at z=0
    for i, (lx, ly) in enumerate(((-490, -220), (490, -220), (-490, 220), (490, 220))):
        parts.append(s3d.at(s3d.material(s3d.box("bench_leg_%d" % i, 60, 60, 820), *OAK), x=lx, y=ly, z=0))
    # Lower shelf plank
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 980, 440, 30), *OAK), z=220))
    # Thick oak benchtop
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1100, 560, 60), *OAK), z=820))
    # Green apron trim along front edge
    parts.append(s3d.at(s3d.material(s3d.box("apron_trim", 1040, 24, 90), *GREEN), y=-268, z=790))
    # Red vise block on the left end
    parts.append(s3d.at(s3d.material(s3d.box("vise_block", 140, 140, 120), *RED), x=-420, y=-140, z=880))
    # Toy mallet lying on the bench
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mallet_handle", 26, 260), *OAK), x=60, y=60, z=893, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mallet_head", 90, 150), *RED), x=190, y=-15, z=940, rx=90))
    # Two paint pots
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("paint_pot_red", 80, 90), *RED), x=330, y=-120, z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("paint_pot_green", 80, 90), *GREEN), x=430, y=-60, z=880))
    # Half-built wooden duck: body, head, beak
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("duck_body", 150), *OAK), x=-120, y=80, z=880))
        parts.append(s3d.at(s3d.material(s3d.sphere("duck_head", 90), *OAK), x=-120, y=20, z=950))
        parts.append(s3d.at(s3d.material(s3d.box("duck_beak", 40, 50, 24), *BRASS), x=-120, y=-30, z=980))
    return s3d.assembly("xmas_elf_workshop_bench", *parts)
