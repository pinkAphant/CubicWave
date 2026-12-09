"""Rust C12 crimson skin furnace seated at z=0: crimson (#9e1b24) and weathered brass (#c59b27) beehive smelting furnace with arched firebox, chimney flue, and stone base. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#9E1B24")
BRASS = ("brass", "#C59B27")
STONE = ("concrete", "#68655E")
EMBER = ("light", "#FF5A1A")

W, D, H = 900, 900, 1450


def build():
    parts = []
    # Stone base plinth (z=0..120)
    plinth = s3d.at(s3d.material(s3d.box("furnace_plinth", W, D, 120), *STONE), z=0)
    parts.append(plinth)

    # Octagonal crimson beehive body (z=120..1050)
    with s3d.facets(8):
        body = s3d.at(s3d.material(s3d.cylinder("furnace_body", 820, 930), *CRIMSON), z=120)
        parts.append(body)

        # Weathered brass reinforcing bands
        for bz in (280, 620):
            band = s3d.at(s3d.material(s3d.cylinder(f"brass_band_{bz}", 850, 40), *BRASS), z=bz)
            parts.append(band)

        # Octagonal chimney flue (z=1050..1450)
        flue = s3d.at(s3d.material(s3d.cylinder("chimney_flue", 340, 400), *CRIMSON), z=1050)
        flue_cap = s3d.at(s3d.material(s3d.cylinder("flue_brass_cap", 380, 40), *BRASS), z=1410)
        parts.extend([flue, flue_cap])

    # Arched firebox opening on -Y front (y = -410)
    hearth = s3d.at(s3d.material(s3d.box("firebox_hearth", 360, 120, 360), *STONE), y=-380, z=120)
    ember = s3d.at(s3d.material(s3d.box("firebox_embers", 260, 40, 220), *EMBER), y=-420, z=140)
    parts.extend([hearth, ember])

    return s3d.assembly("c12_crimson_furnace", *parts)
