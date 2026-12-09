"""Incense & Resin Drawer Console 940x380x840 mm seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#543622")
BRASS = ("brass", "#D8A84E")
SMOKE = ("smoke", "#D8DCE0")


def build():
    parts = []
    # Carved walnut side table with 4 legs, apron, and lower shelf
    for sx in (-430, 430):
        for sy in (-150, 150):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 48, 48, 740), *WALNUT), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 860, 300, 24), *WALNUT), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("apron_front", 860, 24, 120), *WALNUT), y=-178, z=600))
    parts.append(s3d.at(s3d.material(s3d.box("table_top", 940, 380, 40), *WALNUT), z=720))

    # Brass dragon incense burner + smoke wisps
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("burner_foot", 140, 24), *BRASS), x=220, z=760))
        parts.append(s3d.at(s3d.material(s3d.sphere("burner_belly", 160), *BRASS), x=220, z=784))
        parts.append(s3d.at(s3d.material(s3d.cone("burner_lid", 150, 90, d2=24), *BRASS), x=220, z=900))
        parts.append(s3d.at(s3d.material(s3d.sphere("smoke_wisp_1", 48), *SMOKE), x=220, z=990))
        parts.append(s3d.at(s3d.material(s3d.sphere("smoke_wisp_2", 34), *SMOKE), x=240, y=10, z=1040))
    asm = s3d.assembly("apothecary_incense_console", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
