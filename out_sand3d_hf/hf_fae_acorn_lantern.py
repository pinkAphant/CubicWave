"""hf_fae_acorn_lantern — Fae glade acorn street lantern.

Square dark walnut plinth (240 x 240 x 60 at z=0), 8-facet walnut post
(d=110, h=1100 at z=60), horizontal brass arm box (60 x 260 x 50 centered
at x=0, y=100, z=1160), brass acorn cap cone (d=180, h=70 at y=200,
z=1040), and glowing amber acorn sphere (d=140 at y=200, z=970) touching
the cap base.
"""
import sand3d as s3d

WALNUT = ("walnut", "#5E3A20")
BRASS = ("brass", "#D8A84E")
AMBER = ("light", "#FFBF4D")


def build():
    plinth = s3d.material(s3d.box("plinth", 240, 240, 60), *WALNUT)
    s3d.at(plinth, z=0)

    post = s3d.material(s3d.cylinder("post", 110, 1100), *WALNUT)
    s3d.at(post, z=60)

    arm_box = s3d.material(
        s3d.at(s3d.box("arm_box", 60, 260, 50), x=0, y=100, z=1160), *BRASS
    )
    s3d.at(arm_box, ry=-90)

    globe = s3d.material(s3d.sphere("globe", 140), *AMBER)
    # Top of sphere (z + radius = 70) touches the cap base at z = 1040
    # So sphere frame origin: z = 1040 - 70 = 970
    s3d.at(globe, y=200, z=970)

    cap = s3d.material(s3d.cone("cap", 180, 70), *BRASS)
    # Cap base plane at z = 1040; frame origin of cone aligns with base
    s3d.at(cap, y=200, z=1040)

    return s3d.assembly("hf_fae_acorn_lantern", plinth, post, arm_box, globe, cap)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/hf_fae_acorn_lantern_3x3.glb")
