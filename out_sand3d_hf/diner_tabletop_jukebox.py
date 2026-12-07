"""Retro chrome booth tabletop wallbox jukebox selector with song cards and cyan ribs."""
import sand3d as s3d

CHROME = ("chrome", "#D8E0E6")
CARD_WHITE = ("glossy_plastic", "#F4EFE4")
CARD_RED = ("glossy_plastic", "#D4342C")
BTN_YELLOW = ("plastic", "#F0C428")
CYAN_GLOW = ("light", "#3CE4FF")
DARK_TRIM = ("painted_metal", "#25282E")

W, D, H = 320, 180, 380


def build():
    parts = []
    # Chunky ribbed chrome housing (312 x 176 x 340) with recessed rear/underside service cavity
    body_raw = s3d.extrude("jukebox_housing", s3d.rect(312, 176, chamfer=16), 340)
    body_raw = s3d.at(s3d.material(body_raw, *CHROME), y=2, z=0)
    cavity = s3d.at(s3d.box("rear_service_cavity", 260, 136, 300), x=0, y=26, z=0)
    body = s3d.cut(body_raw, cavity)
    crown = s3d.at(s3d.material(s3d.box("jukebox_arch_crown", 250, 152, 42), *CHROME), x=0, y=2, z=336)
    parts.extend([body, crown])

    # Glowing cyan side accent ribs
    for side, sx in (("left", -154), ("right", 154)):
        rib = s3d.at(s3d.material(s3d.box(f"cyan_accent_rib_{side}", 12, 120, 260), *CYAN_GLOW), x=sx, y=0, z=44)
        parts.append(rib)

    # Angled twin page-frame windows displaying white-and-red song-card strips
    for side, wx in (("left", -68), ("right", 68)):
        bezel = s3d.at(s3d.material(s3d.box(f"page_window_bezel_{side}", 104, 18, 176), *DARK_TRIM), x=wx, y=-80, z=138)
        card = s3d.at(s3d.material(s3d.box(f"song_card_strip_{side}", 88, 12, 158), *CARD_WHITE), x=wx, y=-84, z=146)
        header = s3d.at(s3d.material(s3d.box(f"song_card_header_{side}", 82, 10, 22), *CARD_RED), x=wx, y=-88, z=276)
        parts.extend([bezel, card, header])

    # Twin vertical columns of red and yellow selector pushbuttons
    for c_i, bx in enumerate((-132, 132)):
        for r_i in range(4):
            bz = 156 + r_i * 36
            b_mat = CARD_RED if r_i % 2 == 0 else BTN_YELLOW
            btn = s3d.at(s3d.material(s3d.box(f"selector_btn_{c_i+1}_{r_i+1}", 18, 14, 20), *b_mat), x=bx, y=-84, z=bz)
            parts.append(btn)

    # Top chrome coin slot
    coin_slot = s3d.at(s3d.material(s3d.box("top_coin_slot", 44, 48, 14), *DARK_TRIM), x=0, y=-26, z=366)
    parts.append(coin_slot)

    return s3d.assembly("diner_tabletop_jukebox", *parts)
