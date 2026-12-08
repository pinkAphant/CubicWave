"""Gothic spellbook lectern with tripod pedestal, open grimoire, and candle."""
import sand3d as s3d

WALNUT = ("walnut", "#382319")
OAK = ("oak", "#5A3A26")
FABRIC = ("fabric", "#E6DEC8")
VELVET = ("velvet", "#7A1A22")
CANDLE = ("light", "#FF9A28")
BRASS = ("brass", "#C99A3E")


def build():
    parts = []
    # Tripod pedestal seated at z=0
    for i, (lx, ly) in enumerate([(-180, -140), (180, -140), (0, 180)]):
        foot = s3d.at(s3d.material(s3d.box(f"tripod_foot_{i}", 64, 64, 24), *WALNUT), x=lx, y=ly, z=0)
        leg = s3d.at(s3d.material(s3d.box(f"tripod_leg_{i}", 44, 44, 920), *WALNUT), x=lx, y=ly, z=24)
        parts.extend([foot, leg])

    # Central column & angled oak book rest (z=920..1020)
    with s3d.facets(8):
        column = s3d.at(s3d.material(s3d.cylinder("lectern_column", 110, 900), *WALNUT), z=24)
        parts.append(column)

    rest = s3d.at(s3d.material(s3d.box("book_rest", 560, 480, 36), *OAK), z=920)
    parts.append(rest)

    # Open grimoire book (z=956..1060)
    cover = s3d.at(s3d.material(s3d.box("grimoire_cover", 480, 340, 16), *VELVET), z=956)
    pages_l = s3d.at(s3d.material(s3d.box("grimoire_pages_l", 210, 310, 64), *FABRIC), x=-115, z=972)
    pages_r = s3d.at(s3d.material(s3d.box("grimoire_pages_r", 210, 310, 64), *FABRIC), x=115, z=972)
    parts.extend([cover, pages_l, pages_r])

    # Velvet ribbon bookmark draping over front edge
    ribbon = s3d.at(s3d.material(s3d.box("velvet_ribbon", 24, 120, 12), *VELVET), x=0, y=-180, z=956)
    parts.append(ribbon)

    # Side brass candle holder + glowing candle (z=956..1240)
    with s3d.facets(8):
        holder = s3d.at(s3d.material(s3d.cylinder("candle_holder", 72, 24), *BRASS), x=220, y=140, z=956)
        candle = s3d.at(s3d.material(s3d.cylinder("candle_wax", 32, 260), *CANDLE), x=220, y=140, z=980)
        parts.extend([holder, candle])

    return s3d.assembly("sd_potion_apothecary_spellbook_lectern_skull", *parts)
