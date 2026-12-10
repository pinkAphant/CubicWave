"""Vice City C12 club_malibu stucco balcony seated at z=0: midnight navy (#1b2440) and hot pink (#ff4d8d) curved Art Deco stucco balcony with chrome rail and fluted fascia. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

NAVY = ("painted_metal", "#1B2440")
PINK = ("painted_metal", "#FF4D8D")
CHROME = ("chrome", "#D8E0E8")
GLASS = ("glass", "#7FD4FF")

W, D, H = 750, 1050, 2000


def build():
    s3d.facets(8)
    parts = []
    # curved stucco balcony floor slab (z=0..120)
    slab = s3d.at(s3d.material(s3d.box("balcony_slab", W, D, 120), *NAVY), z=0)
    parts.append(slab)
    # fluted pink fascia band around the slab edge (z=120..260)
    fascia = s3d.at(s3d.material(s3d.box("fluted_fascia", W - 20, D - 20, 140), *PINK), z=120)
    parts.append(fascia)
    # curved chrome top rail arc over the back edge
    with s3d.facets(8):
        rail = s3d.wire("chrome_rail_arc", [(-W // 2 + 40, D // 2 - 60, 900),
                                             (0, D // 2 - 60, H),
                                             (W // 2 - 40, D // 2 - 60, 900)], 40)
    parts.append(s3d.material(rail, *CHROME))
    # balustrade posts along the back edge
    for i, px in enumerate((-W // 2 + 60, 0, W // 2 - 60)):
        post = s3d.at(s3d.material(s3d.box(f"balustrade_post_{i}", 40, 40, 780), *CHROME),
                      x=px, y=D // 2 - 80, z=260)
        parts.append(post)
    # midnight navy glass door panel on the back wall
    door = s3d.at(s3d.material(s3d.box("navy_glass_door", 620, 30, 1500), *GLASS),
                   y=D // 2 - 60, z=260)
    parts.append(door)
    # pink Art Deco side fin walls
    for i, sx in enumerate((-W // 2 + 30, W // 2 - 30)):
        fin = s3d.at(s3d.material(s3d.box(f"deco_fin_{i}", 60, D - 200, 1200), *PINK),
                     x=sx, z=260)
        parts.append(fin)
    return s3d.assembly("vice_malibu_stucco_balcony", *parts)
