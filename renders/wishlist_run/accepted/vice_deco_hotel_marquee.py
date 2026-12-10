"""Vice City C12 art_deco_gold hotel marquee seated at z=0: cream travertine and brushed brass Art Deco hotel entrance marquee awning with stepped fins and neon trim."""
import sand3d as s3d

TRAVERTINE = ("concrete", "#EBE1CE")
BRASS = ("brass", "#D4A843")
NEON = ("light", "#FF42A8")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    # Twin fluted brass columns seated at z=0
    for sx in (-420, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"col_base_{sx}", 180, 180, 80), *BRASS), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"col_shaft_{sx}", 120, 120, 2080), *BRASS), x=sx, z=80))
        parts.append(s3d.at(s3d.material(s3d.box(f"col_cap_{sx}", 180, 180, 80), *BRASS), x=sx, z=2160))

    # Stepped cream travertine marquee canopy (2400 mm wide)
    parts.append(s3d.at(s3d.material(s3d.box("marquee_step_1", 2400, 1200, 120), *TRAVERTINE), z=2240))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_step_2", 2000, 960, 100), *TRAVERTINE), z=2360))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_crown", 1400, 640, 60), *BRASS), z=2460))

    # Pink neon trim strip along front fascia
    parts.append(s3d.at(s3d.material(s3d.box("neon_fascia", 2320, 24, 48), *NEON), y=-604, z=2270))
    return s3d.assembly("vice_deco_hotel_marquee", *parts)
