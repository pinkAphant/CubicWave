"""Stylized low-poly trophy case housing a folded numbered team jersey."""
import sand3d as s3d

OAK = ("oak", "#5A3822")
FABRIC = ("fabric", "#265898")
GLASS = ("glass", "#A8D0E4")
WHITE = ("painted_metal", "#F4F6FA")


def build():
    parts = []
    # Oak outer frame (980 x 160 x 1220)
    parts.append(s3d.at(s3d.material(s3d.box("case_back", 980, 24, 1220), *OAK), y=68, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("case_left", 48, 160, 1220), *OAK), x=-466, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("case_right", 48, 160, 1220), *OAK), x=466, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("case_top", 884, 160, 48), *OAK), z=1172))
    parts.append(s3d.at(s3d.material(s3d.box("case_bottom", 884, 160, 48), *OAK), z=0))

    # Folded team jersey inside
    parts.append(s3d.at(s3d.material(s3d.box("folded_jersey", 420, 48, 480), *FABRIC), y=24, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("jersey_number", 140, 12, 180), *WHITE), y=-4, z=520))

    # Clear glass front pane
    parts.append(s3d.at(s3d.material(s3d.box("front_glass", 884, 12, 1124), *GLASS), y=-68, z=48))

    return s3d.assembly("ev_trophy_case_jersey_shadowbox", *parts)
