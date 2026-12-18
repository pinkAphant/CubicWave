"""Stylized low-poly festival acoustic merch kiosk with angled display wall."""
import sand3d as s3d

OAK = ("oak", "#8A5E36")
DARK_METAL = ("painted_metal", "#1E2024")
CREAM = ("painted_metal", "#F2EAD8")
BRASS = ("brass", "#D6A84C")

WIDTH = 1900
DEPTH = 1100
HEIGHT = 2300


def build():
    parts = []
    # Slatted oak counter base (z=0..960)
    counter_base = s3d.at(
        s3d.material(s3d.box("kiosk_counter_base", WIDTH, DEPTH - 120, 920), *OAK),
        y=60,
        z=0,
    )
    counter_top = s3d.at(
        s3d.material(s3d.box("kiosk_counter_top", WIDTH, DEPTH, 60), *OAK),
        y=0,
        z=920,
    )
    parts.extend([counter_base, counter_top])

    # Angled painted_metal vinyl/poster display wall at rear (z=980..2300)
    display_wall = s3d.at(
        s3d.material(s3d.box("vinyl_display_wall", WIDTH, 80, 1320), *DARK_METAL),
        y=DEPTH // 2 - 40,
        z=980,
    )
    poster_panel = s3d.at(
        s3d.material(s3d.box("poster_display_panel", WIDTH - 200, 20, 620), *CREAM),
        y=DEPTH // 2 - 88,
        z=1320,
    )
    parts.extend([display_wall, poster_panel])

    # Cash register on counter
    register = s3d.at(
        s3d.material(s3d.box("cash_register", 320, 260, 220), *BRASS),
        x=-560,
        y=-120,
        z=980,
    )
    parts.append(register)

    return s3d.assembly("ev_festival_booth_acoustic_merch_kiosk", *parts)
