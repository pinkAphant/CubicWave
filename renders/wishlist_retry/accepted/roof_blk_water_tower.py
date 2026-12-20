"""Rooftop industrial matte_black water tower on braced steel legs."""
import sand3d as s3d

STEEL = ("steel", "#22252a")
ALUM = ("aluminium", "#c4cbd1")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-520, -520), (520, -520), (-520, 520), (520, 520))):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 120, 120, 1100), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("brace_f", 1040, 80, 80), *STEEL), y=-520, z=420))
        parts.append(s3d.at(s3d.material(s3d.box("brace_b", 1040, 80, 80), *STEEL), y=520, z=420))
        parts.append(s3d.at(s3d.material(s3d.box("brace_l", 80, 1040, 80), *STEEL), x=-520, z=420))
        parts.append(s3d.at(s3d.material(s3d.box("brace_r", 80, 1040, 80), *STEEL), x=520, z=420))
        parts.append(s3d.at(s3d.material(s3d.box("deck", 1400, 1400, 100), *STEEL), z=1100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank", 1200, 800), *STEEL), z=1200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_band_1", 1240, 60), *ALUM), z=1400))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_band_2", 1240, 60), *ALUM), z=1700))
        parts.append(s3d.at(s3d.material(s3d.cone("roof_cone", 1300, 400, d2=120), *ALUM), z=2000))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vent_cap", 200, 120), *ALUM), z=2400))
    return s3d.assembly("roof_blk_water_tower", *parts)
