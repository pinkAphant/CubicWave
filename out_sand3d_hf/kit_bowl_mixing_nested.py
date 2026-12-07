"""kit_bowl_mixing_nested — 3 nested retro pastel ceramic mixing bowls, 260 mm dia."""
import sand3d as s3d

MINT = ("ceramic", "#8CC5B0")
BUTTER = ("ceramic", "#F0D175")
CORAL = ("ceramic", "#E58471")


def _bowl(name, mat, rim_d, h, z0):
    r = rim_d // 2
    prof = s3d.poly([(0, 0), (int(r * 0.58), 0), (int(r * 0.92), int(h * 0.3)),
                     (r, h - 8), (r, h), (r - 12, h), (int(r * 0.45), int(h * 0.22)),
                     (0, int(h * 0.22))])
    bowl = s3d.at(s3d.revolve(f"{name}_body", prof), z=z0)
    return s3d.material(bowl, *mat)


def build():
    parts = []
    with s3d.facets(12):
        parts.append(_bowl("large_mint_bowl", MINT, 260, 136, 0))
        parts.append(_bowl("medium_butter_bowl", BUTTER, 212, 112, 16))
        parts.append(_bowl("small_coral_bowl", CORAL, 164, 100, 32))
    return s3d.assembly("kit_bowl_mixing_nested", *parts)
