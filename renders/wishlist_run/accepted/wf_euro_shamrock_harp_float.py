"""St. Patrick's golden harp & shamrock float seated at z=0."""
import sand3d as s3d

EMERALD = ("painted_metal", "#1F8A42")
BRASS = ("brass", "#E2B644")
GOLD = ("brass", "#F2C94C")
DARK = ("painted_metal", "#14261C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("float_base", 2700, 1200, 220), *EMERALD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skirt_trim", 2740, 1240, 80), *GOLD), z=220))
    # Towering Celtic harp frame on left
    parts.append(s3d.at(s3d.material(s3d.box("harp_base", 420, 420, 180), *BRASS), x=-780, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("harp_col", 140, 140, 1650), *BRASS), x=-780, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("harp_neck", 920, 120, 140), *BRASS), x=-480, z=2030, ry=-24))
    parts.append(s3d.at(s3d.material(s3d.box("harp_soundbox", 320, 220, 620), *DARK), x=-780, z=480))
    for i in range(5):
        parts.append(s3d.at(s3d.material(s3d.box(f"harp_str_{i}", 16, 16, 1380), *GOLD), x=-700 + i * 68, z=560))
    # Shamrock clover arch on right
    parts.append(s3d.at(s3d.material(s3d.box("clover_stem", 90, 90, 1150), *EMERALD), x=720, z=300))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("clover_l", 460), *EMERALD), x=480, z=1420))
        parts.append(s3d.at(s3d.material(s3d.sphere("clover_r", 460), *EMERALD), x=960, z=1420))
        parts.append(s3d.at(s3d.material(s3d.sphere("clover_t", 460), *EMERALD), x=720, z=1780))
    return s3d.assembly("wf_euro_shamrock_harp_float", *parts)
