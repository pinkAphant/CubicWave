"""Cast brass skull novelty ashtray 136x154x88 mm with hollowed cranium bowl."""
import sand3d as s3d

WIDTH = 136
DEPTH = 154
HEIGHT = 88

BRASS = ("brass", "#B89038")
DARK_BRASS = ("brass", "#7A5E22")


def build():
    parts = []
    # Jaw base + cheekbone block (offset z=4 to avoid coplanar bottom with cranium)
    jaw = s3d.at(s3d.material(s3d.box("skull_jaw_base", 92, 68, 28), *BRASS), y=-43, z=4)
    parts.append(jaw)

    # Cranium dome with carved hollow ash bowl
    with s3d.facets(12):
        cranium = s3d.at(s3d.material(s3d.cylinder("skull_cranium", 136, 88), *BRASS), y=9, z=0)
        bowl_cut = s3d.at(s3d.cylinder("cranium_ash_cavity", 96, 56), y=9, z=36)
        cranium_hollow = s3d.cut(cranium, bowl_cut)
    parts.append(cranium_hollow)

    # Twin cheekbone cigarette grooves/rests
    for sx in (-46, 46):
        rest = s3d.at(s3d.material(s3d.box(f"cheek_rest_{sx}", 24, 34, 16), *BRASS), x=sx, y=-42, z=28)
        parts.append(rest)

    # Eye sockets & nasal bridge detail (flush with cranium front)
    with s3d.facets(8):
        for sx in (-26, 26):
            eye = s3d.at(s3d.material(s3d.cylinder(f"eye_socket_{sx}", 26, 14), *DARK_BRASS), x=sx, y=-54, z=44, rx=90)
            parts.append(eye)
        nose = s3d.at(s3d.material(s3d.cone("nasal_ridge", 18, 16, d2=6), *DARK_BRASS), y=-56, z=26, rx=90)
        parts.append(nose)

    return s3d.assembly("ashtray_skull_brass", *parts)
