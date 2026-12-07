"""dining_table_bistro_square_2seat: 800x800x750 compact 2-seat bistro table.

Cast-steel cruciform pedestal base (steel #2B2F34) with a 10-facet central column
(d=72mm) supporting a chamfered square marble-look top (800x800x32 at z=718..750,
marble #ECE9E2) wrapped in a crisp 12mm brass edge trim band (#CCA03D).
"""
import sand3d as s3d

W, D, H = 800, 800, 750
STEEL = ("steel", "#2B2F34")
MARBLE = ("marble", "#ECE9E2")
BRASS = ("brass", "#CCA03D")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "table_body",
    "mass_kg": {"table_body": 30.0},
    "root_extras": {"propRole": "dining_table", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    # cast-steel cruciform pedestal base: four arcing feet at z=0..60
    base = s3d.material(
        s3d.at(s3d.box("base_cross_x", 560, 120, 60), z=0), *STEEL)
    base = s3d.join(
        base,
        s3d.material(s3d.at(s3d.box("base_cross_y", 120, 560, 60), z=0), *STEEL),
        s3d.material(s3d.at(s3d.box("base_plinth", 180, 180, 40), z=60), *STEEL),
    )

    # central 10-facet steel column d=72
    with s3d.facets(10):
        column = s3d.material(
            s3d.at(s3d.cylinder("column", 72, 628), z=100), *STEEL)

    # steel collar under the top
    with s3d.facets(10):
        collar = s3d.material(
            s3d.at(s3d.cylinder("top_collar", 140, 20), z=698), *STEEL)

    # crisp 12mm brass edge trim band: ring with inner wall clear of the marble
    band = s3d.at(s3d.box("brass_edge_band", 800, 800, 32), z=718)
    band = s3d.cut(band, s3d.at(s3d.box("band_inner_cut", 760, 760, 40), z=712))
    band = s3d.material(band, *BRASS)

    # chamfered square marble-look top sitting inside the band
    top = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("marble_top", 776, 776, 26), z=722), 6, "top"),
        *MARBLE)

    return s3d.assembly("dining_table_bistro_square_2seat", base, column, collar,
                        band, top)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/dining_table_bistro_square_2seat.glb")
