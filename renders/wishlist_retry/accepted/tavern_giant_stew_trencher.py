"""Hearty Stew Trencher Bowl 460x460x220 mm seated at z=0: turned oak thick wooden bowl filled with soil stew, floating carrots, and oak ladle (s3d.facets(12))."""
import sand3d as s3d

OAK = ("oak", "#704A2C")
LADLE = ("oak", "#8C623A")
STEW = ("soil", "#7A4224")
CARROT = ("pine", "#D97B2A")


def build():
    parts = []
    with s3d.facets(12):
        bowl = s3d.at(s3d.material(s3d.cylinder("trencher_bowl", 460, 140), *OAK), z=0)
        cavity = s3d.at(s3d.cylinder("bowl_cavity", 390, 120), z=30)
        parts.append(s3d.cut(bowl, cavity))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stew_fill", 386, 90), *STEW), z=30))
        for i, (cx, cy) in enumerate(((-70, 40), (60, -50), (30, 70))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"carrot_{i}", 44, 24), *CARROT), x=cx, y=cy, z=118))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ladle_cup", 90, 40), *LADLE), x=120, y=0, z=120))
        parts.append(s3d.at(s3d.material(s3d.box("ladle_handle", 24, 24, 140), *LADLE), x=120, y=0, z=120, ry=20))
    return s3d.assembly("tavern_giant_stew_trencher", *parts)
