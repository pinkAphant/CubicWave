"""Stylized low-poly checkered racing cup award statuette (380x340x640mm)."""
import sand3d as s3d

MARBLE = ("marble", "#24262A")
CHROME = ("chrome", "#D8DEE6")
SILVER = ("chrome", "#C8D0D8")
BLACK = ("painted_metal", "#14161A")


def build():
    parts = []
    with s3d.facets(12):
        # Columned marble trophy base seated at z=0
        plinth = s3d.at(s3d.material(s3d.box("marble_plinth", 340, 340, 48), *MARBLE), z=0)
        col_1 = s3d.at(s3d.material(s3d.cylinder("marble_column_1", 180, 140), *MARBLE), z=48)
        cap_1 = s3d.at(s3d.material(s3d.cylinder("marble_cap_1", 240, 32), *MARBLE), z=188)
        col_2 = s3d.at(s3d.material(s3d.cylinder("marble_column_2", 120, 110), *MARBLE), z=220)
        cap_2 = s3d.at(s3d.material(s3d.cylinder("marble_cap_2", 200, 28), *MARBLE), z=330)
        parts.extend([plinth, col_1, cap_1, col_2, cap_2])

        # Spun silver cup (hollowed with s3d.shell)
        cup_foot = s3d.at(s3d.material(s3d.cylinder("cup_foot", 110, 24), *SILVER), z=358)
        cup_bowl = s3d.at(s3d.material(s3d.shell(s3d.cylinder("cup_bowl", 180, 150), 10, open="+Z"), *SILVER), z=382)
        parts.extend([cup_foot, cup_bowl])

        # Twin chrome checkered flags rising to z=640
        for side, sx in [("left", -1), ("right", 1)]:
            pole = s3d.at(s3d.material(s3d.cylinder(f"flag_pole_{side}", 16, 260), *CHROME), x=sx * 110, z=358)
            banner = s3d.at(s3d.material(s3d.box(f"flag_banner_{side}", 140, 14, 96), *CHROME), x=sx * 170, z=544)
            check = s3d.at(s3d.material(s3d.box(f"flag_check_{side}", 60, 18, 48), *BLACK), x=sx * 170, z=568)
            parts.extend([pole, banner, check])

    return s3d.assembly("ev_award_statuette_checkered_racing_cup", *parts)
