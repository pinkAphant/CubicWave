"""Carved Tiki Battle Totem 560x560x2180 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6E4628")
RED = ("painted_metal", "#D83828")
CYAN = ("painted_metal", "#38B8C8")
EYE = ("light", "#FF8822")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rock_plinth", 560, 120), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tiki_base", 420, 620), *OAK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tiki_mid", 460, 620), *OAK), z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tiki_top", 440, 560), *OAK), z=1360))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crown_rim", 520, 80), *RED), z=1920))
        parts.append(s3d.at(s3d.material(s3d.cone("crown_spike", 220, 180, d2=20), *OAK), z=2000))
        for i, z in enumerate((320, 940, 1560)):
            parts.append(s3d.at(s3d.material(s3d.box(f"stripe_{i}", 480, 480, 60), *(RED if i % 2 == 0 else CYAN)), z=z))
            for sx in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.box(f"eye_{i}_{sx}", 90, 40, 90), *EYE), x=sx * 110, y=-230, z=z + 120))
    return s3d.assembly("totem_carved_tiki_battle", *parts)
