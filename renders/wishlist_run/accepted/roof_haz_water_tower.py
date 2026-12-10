"""Industrial gray and safety yellow elevated rooftop wooden-stave water tower on braced steel legs."""
import sand3d as s3d

STEEL = ("steel", "#727880")
YELLOW = ("painted_metal", "#e5b822")
WOOD = ("oak", "#8a623c")
DARK = ("steel", "#363a40")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-480, -480), (480, -480), (-480, 480), (480, 480))):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 90, 90, 1280), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("cross_beam_x", 1060, 80, 80), *STEEL), y=-480, z=1180))
        parts.append(s3d.at(s3d.material(s3d.box("cross_beam_x2", 1060, 80, 80), *STEEL), y=480, z=1180))
        parts.append(s3d.at(s3d.material(s3d.box("cross_beam_y", 80, 1060, 80), *STEEL), x=-480, z=1180))
        parts.append(s3d.at(s3d.material(s3d.box("cross_beam_y2", 80, 1060, 80), *STEEL), x=480, z=1180))
        parts.append(s3d.at(s3d.material(s3d.box("tank_deck", 1240, 1240, 60), *DARK), z=1280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stave_tank", 1120, 820), *WOOD), z=1340))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_band_1", 1150, 40), *YELLOW), z=1480))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_band_2", 1150, 40), *YELLOW), z=1960))
        parts.append(s3d.at(s3d.material(s3d.cone("conical_cap", 1220, 240, d2=80), *YELLOW), z=2160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_vent", 120, 120), *DARK), z=2280))
    return s3d.assembly("roof_haz_water_tower", *parts)
