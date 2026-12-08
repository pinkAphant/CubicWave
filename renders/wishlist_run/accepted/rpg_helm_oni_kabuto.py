"""Oni Demon Kabuto Helm with tiered neck guard, brass crescent crest, and snarling mask."""
import sand3d as s3d

HELM_DARK = ("painted_metal", "#28242C")
HELM_RED = ("painted_metal", "#A82424")
BRASS = ("brass", "#E2B44C")
STEEL = ("steel", "#3A3F47")


def build():
    parts = []
    with s3d.facets(10):
        # Tiered neck-guard plates (shikoro) seated at z=0
        for i, (d, z0, h) in enumerate([(360, 0, 28), (330, 26, 28), (300, 52, 28), (270, 78, 28)]):
            parts.append(s3d.at(s3d.material(s3d.tube(f"shikoro_tier_{i}", d, d - 36, h), *HELM_DARK), z=z0))

        # Main helmet bowl (hachi)
        bowl = s3d.dome("kabuto_bowl", 250, 140)
        parts.append(s3d.at(s3d.material(bowl, *HELM_DARK), z=104))

        # Snarling red oni mask (menpo)
        mask = s3d.at(s3d.material(s3d.box("oni_mask", 170, 24, 110), *HELM_RED), y=-118, z=110)
        parts.append(mask)
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"fang_{sx}", 22, 18, 42), *HELM_DARK), x=sx * 42, y=-126, z=110))

        # Brass crescent brow crest (maedate)
        parts.append(s3d.at(s3d.material(s3d.box("crest_stem", 24, 24, 110), *BRASS), y=-100, z=220))
        parts.append(s3d.at(s3d.material(s3d.box("crest_bar", 220, 18, 26), *BRASS), y=-100, z=310))
        parts.append(s3d.at(s3d.material(s3d.box("crest_horn_l", 22, 22, 70), *BRASS), x=-105, y=-100, z=310, ry=-25))
        parts.append(s3d.at(s3d.material(s3d.box("crest_horn_r", 22, 22, 70), *BRASS), x=105, y=-100, z=310, ry=25))

    return s3d.assembly("rpg_helm_oni_kabuto", *parts)
