"""Rooftop industrial rusted_ind antenna mast with dish drums and guy-wire base."""
import sand3d as s3d

RUST = ("steel", "#8A432B")
SLATE = ("steel", "#4F565E")
DARK = ("steel", "#2A2E33")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_base", 220, 120), *SLATE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_mast", 80, 2280), *RUST), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dish_drum_1", 360, 140), *SLATE), z=1400))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dish_drum_2", 280, 120), *RUST), z=1900))
        parts.append(s3d.at(s3d.material(s3d.sphere("top_beacon", 110), *RUST), z=2290))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_1", 680, 40, 40), *SLATE), z=1650))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_2", 520, 40, 40), *SLATE), z=2080))
    return s3d.assembly("roof_rust_antenna_mast", *parts)
