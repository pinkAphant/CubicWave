"""Vice City C12 club_malibu deco pilaster seated at z=0: midnight navy (#1b2440) and hot pink (#ff4d8d) stepped Art Deco corner pilaster column with fluted vertical ribs. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

NAVY = ("painted_metal", "#1B2440")
PINK = ("painted_metal", "#FF4D8D")
CHROME = ("chrome", "#D8E0E6")

W, D, H = 550, 550, 2400


def build():
    parts = []
    # stepped Art Deco base (z=0..220)
    parts.append(s3d.material(s3d.box("plinth_1", W, D, 120), *NAVY))
    parts.append(s3d.at(s3d.material(s3d.box("plinth_2", W - 80, D - 80, 100), *PINK), z=120))
    # fluted octagonal shaft (z=220..2080)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("shaft", 420, 1860), *NAVY), z=220))
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box(f"flute_{i}", 34, 34, 1860), *PINK),
                            x=200, z=220, rz=i * 45))
    # stepped capital (z=2080..2400)
    parts.append(s3d.at(s3d.material(s3d.box("capital_1", W - 60, D - 60, 120), *PINK), z=2080))
    parts.append(s3d.at(s3d.material(s3d.box("capital_2", W, D, 200), *NAVY), z=2200))
    return s3d.assembly("vice_malibu_deco_pilaster", *parts)
