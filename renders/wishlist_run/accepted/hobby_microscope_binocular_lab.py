"""Binocular compound laboratory microscope with C-arm frame, X-Y stage, and illuminator."""
import sand3d as s3d

WHITE = ("painted_metal", "#F2F2EE")
DARK = ("painted_metal", "#23262C")
CHROME = ("chrome", "#DCE2E8")
LIGHT = ("light", "#E6F6FF")


def build():
    parts = []
    # Base foot + C-arm column + upper arm
    parts.append(s3d.at(s3d.material(s3d.box("microscope_base", 190, 240, 36), *WHITE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("c_arm_column", 56, 64, 260), *WHITE), x=0, y=76, z=36))
    parts.append(s3d.at(s3d.material(s3d.box("c_arm_top", 64, 180, 48), *WHITE), x=0, y=10, z=260))

    # Mechanical X-Y stage + slide clip + illuminator
    parts.append(s3d.at(s3d.material(s3d.box("xy_stage", 130, 110, 22), *DARK), x=0, y=-10, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("stage_illuminator", 48, 48, 24), *LIGHT), x=0, y=-10, z=36))

    # Revolving nosepiece + 3 objective lenses
    parts.append(s3d.at(s3d.material(s3d.cylinder("nosepiece", 56, 28), *DARK), x=0, y=-10, z=232))
    with s3d.facets(8):
        for i, (ox, oy) in enumerate([(-16, -10), (16, -10), (0, -26)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"objective_{i}", 14, 34), *CHROME), x=ox, y=oy, z=200))

        # Dual angled binocular eyepieces
        for side, ex in [("left", -24), ("right", 24)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"eyepiece_{side}", 26, 64), *DARK), x=ex, y=40, z=296, rx=-28))

    return s3d.assembly("hobby_microscope_binocular_lab", *parts)
