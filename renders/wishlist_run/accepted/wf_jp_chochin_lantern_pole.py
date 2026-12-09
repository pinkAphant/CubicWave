"""Japanese wooden chochin paper-lantern post with three glowing cream drum lanterns."""
import sand3d as s3d

OAK = ("oak", "#5A3822")
PAPER = ("light", "#FFE4A8")
CAP = ("painted_metal", "#22252A")


def build():
    parts = []
    # Base plinth seated at z=0
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_plinth", 420, 120), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_pillar", 110, 2130), *OAK), z=120))

    # Three glowing cream paper drum lanterns along the pillar
    for idx, lz in enumerate((480, 1020, 1560)):
        with s3d.facets(8):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lantern_drum_{idx}", 260, 280), *PAPER), z=lz))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lantern_cap_bot_{idx}", 280, 24), *CAP), z=lz - 12))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lantern_cap_top_{idx}", 280, 24), *CAP), z=lz + 268))

    return s3d.assembly("wf_jp_chochin_lantern_pole", *parts)
