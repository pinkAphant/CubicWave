"""New Orleans wrought-iron balcony railing module with bead bunting seated at z=0: scrolled `steel` (#1f2226) picket balustrade draped in purple-green-gold banners."""
import sand3d as s3d

IRON = ("steel", "#1F2226")
PURPLE = ("painted_metal", "#6B2D85")
GREEN = ("painted_metal", "#2E7D4F")
GOLD = ("painted_metal", "#E0B43E")


def build():
    parts = []
    for sx in (-1160, 1160):
        parts.append(s3d.at(s3d.material(s3d.box(f"end_post_{sx}", 80, 80, 1180), *IRON), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail", 2400, 60, 44), *IRON), z=1136))
    parts.append(s3d.at(s3d.material(s3d.box("bottom_rail", 2320, 44, 40), *IRON), z=120))
    for i in range(11):
        x = -1000 + i * 200
        parts.append(s3d.at(s3d.material(s3d.box(f"picket_{i}", 24, 24, 976), *IRON), x=x, z=160))
        parts.append(s3d.at(s3d.material(s3d.box(f"bead_{i}", 44, 44, 44), *GOLD), x=x, z=1136))
    for i, mat in enumerate((PURPLE, GREEN, GOLD)):
        parts.append(s3d.at(s3d.material(s3d.box(f"banner_{i}", 2280, 16, 120), *mat), y=-38, z=900 - i * 130))
    return s3d.assembly("wf_carnival_mg_balcony_railing", *parts)
