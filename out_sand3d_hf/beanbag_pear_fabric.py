"""Classic pear-shaped low-poly beanbag chair 860x860x880 mm."""
import sand3d as s3d

FAB = ("fabric", "#B8423A")
FAB2 = ("fabric", "#93362F")


def build():
    with s3d.facets(12):
        s0 = s3d.at(s3d.circle(740), z=0)
        s1 = s3d.at(s3d.circle(860), z=240)
        s2 = s3d.at(s3d.circle(800), z=340)
        s3 = s3d.at(s3d.circle(620), y=40, z=560)
        s4 = s3d.at(s3d.circle(300), y=120, z=780)
        s5 = s3d.at(s3d.circle(70), y=160, z=880)
        body = s3d.material(s3d.loft("pear_body", s0, s1, s2, s3, s4, s5), *FAB)
    # Stitched fabric carry tab embedded in the apex peak, kept 5 mm below the z=880 top
    tab = s3d.material(s3d.box("carry_tab", 35, 80, 25), *FAB2)
    tab = s3d.at(tab, y=165, z=850)
    tab = s3d.chamfer(tab, 8)
    return s3d.assembly("beanbag_pear_fabric", body, tab)
