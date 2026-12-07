"""Playful faceted Eiffel Tower spoof landmark on 6000x6000mm C12 pad (h=18000mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#9D9990")
STEEL = ("steel", "#4C535C")
CHROME = ("chrome", "#D8E0E6")
AMBER = ("light", "#FFBF4D")


def build():
    parts = []
    # 4 chamfered concrete plinths at (+-2400, +-2400, z=0..600) -> 6000x6000 total
    for name, px, py in [("fl", -2400, -2400), ("fr", 2400, -2400), ("rl", -2400, 2400), ("rr", 2400, 2400)]:
        parts.append(s3d.at(s3d.material(s3d.chamfer(s3d.box(f"plinth_{name}", 1200, 1200, 600), 60), *CONCRETE), x=px, y=py, z=0))

    # 4 splayed angled steel legs rising from z=600 to first deck at z=4600
    for name, sx, sy in [("fl", -1, -1), ("fr", 1, -1), ("rl", -1, 1), ("rr", 1, 1)]:
        leg_bot = s3d.at(s3d.rect(420, 420), x=sx * 2400, y=sy * 2400, z=600)
        leg_top = s3d.at(s3d.rect(320, 320), x=sx * 1600, y=sy * 1600, z=4600)
        parts.append(s3d.material(s3d.loft(f"lower_leg_{name}", leg_bot, leg_top), *STEEL))

    # First observation gallery deck (z=4600..4900) + perimeter railings
    deck_1 = s3d.at(s3d.material(s3d.box("gallery_deck_1", 4200, 4200, 300), *STEEL), x=0, y=0, z=4600)
    parts.append(deck_1)
    for name, rx, ry, rw, rd in [
        ("f", 0, -2040, 4200, 80), ("b", 0, 2040, 4200, 80),
        ("l", -2040, 0, 80, 4040), ("r", 2040, 0, 80, 4040),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_1_{name}", rw, rd, 320), *STEEL), x=rx, y=ry, z=4900))

    # 4 decorative arch tie-beams spanning 3600mm to engage splayed legs cleanly (offset z on l/r)
    for name, ax, ay, aw, ad, az, ah in [
        ("f", 0, -1720, 3600, 140, 3800, 240),
        ("b", 0, 1720, 3600, 140, 3800, 240),
        ("l", -1720, 0, 140, 3600, 3820, 200),
        ("r", 1720, 0, 140, 3600, 3820, 200),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(f"arch_tie_{name}", aw, ad, ah), *STEEL), x=ax, y=ay, z=az))

    # Tapered mid-shaft (z=4900..10200) -> 4 converging chords
    for name, sx, sy in [("fl", -1, -1), ("fr", 1, -1), ("rl", -1, 1), ("rr", 1, 1)]:
        m_bot = s3d.at(s3d.rect(280, 280), x=sx * 1500, y=sy * 1500, z=4900)
        m_top = s3d.at(s3d.rect(200, 200), x=sx * 950, y=sy * 950, z=10200)
        parts.append(s3d.material(s3d.loft(f"mid_chord_{name}", m_bot, m_top), *STEEL))

    # Second observation deck (z=10200..10450)
    deck_2 = s3d.at(s3d.material(s3d.box("gallery_deck_2", 2400, 2400, 250), *STEEL), x=0, y=0, z=10200)
    parts.append(deck_2)

    # Steep upper 4-chord needle (z=10450..16400)
    for name, sx, sy in [("fl", -1, -1), ("fr", 1, -1), ("rl", -1, 1), ("rr", 1, 1)]:
        u_bot = s3d.at(s3d.rect(180, 180), x=sx * 900, y=sy * 900, z=10450)
        u_top = s3d.at(s3d.rect(110, 110), x=sx * 420, y=sy * 420, z=16400)
        parts.append(s3d.material(s3d.loft(f"upper_chord_{name}", u_bot, u_top), *STEEL))

    # Upper lantern cage (1100x1100, glowing amber core) + chrome antenna mast to z=18000
    lantern_frame = s3d.at(s3d.material(s3d.box("lantern_cap", 1100, 1100, 200), *STEEL), x=0, y=0, z=16400)
    lantern_glow = s3d.at(s3d.material(s3d.box("lantern_amber_core", 720, 720, 480), *AMBER), x=0, y=0, z=15960)
    with s3d.facets(8):
        mast = s3d.at(s3d.material(s3d.cylinder("chrome_antenna_mast", 120, 1400), *CHROME), x=0, y=0, z=16600)
    parts.extend([lantern_frame, lantern_glow, mast])

    return s3d.assembly("mon_eiffel_spoof_lattice_tower", *parts)
