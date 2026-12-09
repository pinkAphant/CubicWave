"""Stylized low-poly velvet-draped fortune booth with brass lantern (1500x1400x2450 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3822")
VELVET = ("velvet", "#6A1C48")
BRASS = ("brass", "#D4A83A")
GLOW = ("light", "#FFD878")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_plinth", 1400, 120), *WALNUT), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_counter", 1320, 860), *WALNUT), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("counter_velvet_top", 1360, 40), *VELVET), z=980))
        parts.append(s3d.at(s3d.material(s3d.cylinder("canopy_post_l", 90, 1300), *WALNUT), x=-560, y=420, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("canopy_post_r", 90, 1300), *WALNUT), x=560, y=420, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("canopy_post_f", 90, 1300), *WALNUT), y=-560, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("canopy_skirt", 1500, 160), *VELVET), z=1420))
        parts.append(s3d.at(s3d.material(s3d.cone("canopy_roof", 1500, 420, d2=120), *VELVET), z=1580))
        parts.append(s3d.at(s3d.material(s3d.sphere("canopy_finial", 120), *BRASS), z=2000))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_cord", 24, 260), *BRASS), y=-420, z=1420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_glow", 160, 200), *GLOW), y=-420, z=1180))
        parts.append(s3d.at(s3d.material(s3d.cone("lantern_cap", 200, 90, d2=40), *BRASS), y=-420, z=1380))
        parts.append(s3d.at(s3d.material(s3d.box("reading_shelf", 620, 220, 36), *WALNUT), y=-690, z=940))
    return s3d.assembly("ev_fortune_booth_velvet_draped_kiosk", *parts)
