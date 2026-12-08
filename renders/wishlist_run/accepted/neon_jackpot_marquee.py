"""Crown-shaped JACKPOT slot-bank topper with chase bulbs and lettering."""
import sand3d as s3d

GOLD = ("painted_metal", "#D8A428")
RED = ("light", "#FF3B30")
YELLOW = ("light", "#FFE45E")
DARK = ("painted_metal", "#22252A")


def build():
    parts = []
    # Stepped gold crown base seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("crown_base", 720, 120, 48), *GOLD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crown_step", 640, 100, 40), *GOLD), z=48))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_back", 600, 44, 232), *DARK), y=24, z=88))

    # 5 crown spires along the top
    for i, sx in enumerate([-260, -130, 0, 130, 260]):
        h_sp = 120 if i == 2 else 90
        parts.append(s3d.at(s3d.material(s3d.box(f"crown_spike_{i}", 48, 48, h_sp), *GOLD), x=sx, z=88))
        parts.append(s3d.at(s3d.material(s3d.box(f"crown_bulb_{i}", 32, 32, 32), *RED), x=sx, z=88 + h_sp))

    # Glowing yellow JACKPOT lettering on front face
    letters = "JACKPOT"
    with s3d.facets(6):
        for i, ch in enumerate(letters):
            lx = -225 + i * 64
            parts.append(s3d.at(s3d.material(s3d.box(f"letter_{i}", 48, 16, 120), *YELLOW), x=lx, y=-26, z=140))

    return s3d.assembly("neon_jackpot_marquee", *parts)
