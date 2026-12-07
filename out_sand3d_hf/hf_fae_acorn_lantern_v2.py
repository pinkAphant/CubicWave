"""hf_fae_acorn_lantern_v2 — Fae glade acorn street lantern: square dark walnut plinth (240x240x60 at z=0), 8-facet walnut post (d=110, h=1100 at z=60), horizontal brass arm box (60x260x50 centered at x=0, y=100, base at z=1160), brass acorn cap cone (d=180, h=70, centered y=200, base at z=1090 so its top touches the arm underside at z=1160), and glowing amber acorn sphere (d=140, centered y=200, center z=1020 so its top touches the cap base at z=1090)

Joints: none (static or rigid prop)
"""
import sand3d as s3d

WALNUT = ("walnut", "#5E3A20")
BRASS = ("brass", "#D8A84E")
AMBER = ("light", "#FFBF4D")


def build():
    plinth = s3d.material(s3d.box("plinth", 240, 240, 60), *WALNUT)
    s3d.at(plinth, z=0)

    with s3d.facets(8):
        post = s3d.material(s3d.cylinder("post", 110, 1100), *WALNUT)
        s3d.at(post, z=60)

    arm_box = s3d.material(s3d.box("arm", 60, 260, 50), *BRASS)
    s3d.at(arm_box, x=0, y=100, z=1160)

    cap = s3d.material(s3d.cone("cap", 180, 70), *BRASS)
    s3d.at(cap, y=200, z=1090)

    sphere = s3d.material(s3d.sphere("globe", 140), *AMBER)
    s3d.at(sphere, y=200, z=1020)

    return s3d.assembly("hf_fae_acorn_lantern_v2", plinth, post, arm_box, cap, sphere)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/hf_fae_acorn_lantern_v2_3x3.glb")
