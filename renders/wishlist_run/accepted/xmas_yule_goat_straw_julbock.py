"""Traditional Scandinavian straw Yule goat (Julbock) seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#D9A05B")
RIBBON = ("velvet", "#C92A2A")


def build():
    parts = []
    with s3d.facets(8):
        # 4 stubby oak straw legs at z=0..110
        for lx in (-62, 62):
            for ly in (-42, 42):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"straw_leg_{lx}_{ly}", 34, 110), *OAK), x=lx, y=ly, z=0))

        # Bundled oak straw body (220 x 140 x 150 at z=90..240)
        parts.append(s3d.at(s3d.material(s3d.box("straw_body", 220, 140, 150), *OAK), z=90))
        # Red velvet ribbon bands around body
        parts.append(s3d.at(s3d.material(s3d.box("body_ribbon_1", 228, 148, 22), *RIBBON), z=130))
        parts.append(s3d.at(s3d.material(s3d.box("body_ribbon_2", 228, 148, 22), *RIBBON), z=190))

        # Neck & head (z=220..340)
        parts.append(s3d.at(s3d.material(s3d.box("goat_neck", 76, 76, 90), *OAK), y=-40, z=220))
        parts.append(s3d.at(s3d.material(s3d.box("goat_head", 96, 110, 76), *OAK), y=-60, z=290))

        # Swept oak straw horns (z=340..420)
        for hx in (-36, 36):
            parts.append(s3d.at(s3d.material(s3d.box(f"horn_base_{hx}", 24, 24, 44), *OAK), x=hx, y=-30, z=340))
            parts.append(s3d.at(s3d.material(s3d.box(f"horn_sweep_{hx}", 24, 68, 24), *OAK), x=hx, y=-44, z=380))

    return s3d.assembly("xmas_yule_goat_straw_julbock", *parts)
