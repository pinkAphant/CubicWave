"""Carved Tiki Battle Totem 560x560x2180 mm seated at z=0: stacked oak carved mask faces with flared nostrils, painted war stripes, and glowing eyes (s3d.facets(8))."""
import sand3d as s3d

OAK = ("oak", "#6E4628")
RED = ("painted_metal", "#D83828")
CYAN = ("painted_metal", "#38B8C8")
GLOW = ("light", "#FF8822")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rock_plinth", 560, 120), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_mask", 440, 520), *OAK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mid_mask", 400, 520), *OAK), z=640))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crown_mask", 380, 520), *OAK), z=1160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crown_cap", 420, 80), *OAK), z=1680))
        parts.append(s3d.at(s3d.material(s3d.cone("crown_spike", 160, 420, d2=20), *OAK), z=1760))
        for i, (mx, my) in enumerate(((0, -200), (0, 200), (-200, 0), (200, 0))):
            parts.append(s3d.at(s3d.material(s3d.box(f"stripe_{i}", 220, 24, 90), *(RED if i % 2 == 0 else CYAN)), x=mx, y=my, z=700 + i * 60))
            parts.append(s3d.at(s3d.material(s3d.box(f"eye_{i}", 90, 24, 60), *GLOW), x=mx, y=my, z=1300 + i * 40))
    return s3d.assembly("totem_carved_tiki_battle", *parts)
