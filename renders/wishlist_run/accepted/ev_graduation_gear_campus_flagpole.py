"""Stylized low-poly graduation gear (campus flagpole) with oak staff and draped banner."""
import sand3d as s3d

BRASS = ("brass", "#D4A83A")
OAK = ("oak", "#865A34")
FABRIC = ("fabric", "#204888")

WIDTH = 620
DEPTH = 620
HEIGHT = 2950


def build():
    with s3d.facets(12):
        # Weighted brass indoor ceremonial base seated at z=0
        base_1 = s3d.at(
            s3d.material(s3d.cylinder("ceremonial_base_1", 620, 64), *BRASS),
            x=0,
            y=0,
            z=0,
        )
        base_2 = s3d.at(
            s3d.material(s3d.cylinder("ceremonial_base_2", 420, 56), *BRASS),
            x=0,
            y=0,
            z=64,
        )
        base_collar = s3d.at(
            s3d.material(s3d.cylinder("staff_collar", 120, 90), *BRASS),
            x=0,
            y=0,
            z=120,
        )

        # 2950 mm oak staff
        staff = s3d.at(
            s3d.material(s3d.cylinder("oak_staff", 56, 2710), *OAK),
            x=0,
            y=0,
            z=120,
        )

        # Gold eagle finial (stylized low-poly sphere + beak)
        finial_ball = s3d.at(
            s3d.material(s3d.sphere("eagle_finial_ball", 130), *BRASS),
            x=0,
            y=0,
            z=2820,
        )
        finial_beak = s3d.at(
            s3d.material(s3d.cone("eagle_finial_beak", 56, 70, d2=12), *BRASS),
            x=0,
            y=-55,
            z=2875,
            rx=90,
        )

        # Draped fabric banner
        banner = s3d.at(
            s3d.material(s3d.box("campus_banner", 360, 24, 680), *FABRIC),
            x=180,
            y=0,
            z=2080,
        )
        banner_top = s3d.at(
            s3d.material(s3d.box("banner_crossbar", 380, 34, 34), *BRASS),
            x=180,
            y=0,
            z=2760,
        )

    return s3d.assembly(
        "ev_graduation_gear_campus_flagpole",
        base_1,
        base_2,
        base_collar,
        staff,
        finial_ball,
        finial_beak,
        banner,
        banner_top,
    )
