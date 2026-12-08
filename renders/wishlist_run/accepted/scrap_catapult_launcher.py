"""Torsion-spring scrap-metal mini-catapult with twin coil-spring packs and hubcap sling."""
import sand3d as s3d

OAK = ("oak", "#7A5836")
STEEL = ("steel", "#45494E")
ARM_WOOD = ("walnut", "#6D4128")
HUBCAP = ("chrome", "#B8C0C8")


def build():
    parts = []
    # Oak timber sled frame (1150 x 1650 x 120)
    for sx in (-515, 515):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}", 120, 1650, 120), *OAK), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cross_front", 1150, 120, 120), *OAK), y=-620, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cross_rear", 1150, 120, 120), *OAK), y=620, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cross_mid", 1150, 120, 120), *OAK), y=0, z=0))

    # Twin steel coil-spring packs (z=120..620)
    with s3d.facets(8):
        for sx in (-340, 340):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"spring_pack_{sx}", 180, 500), *STEEL), x=sx, y=-120, z=120))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"spring_cap_{sx}", 210, 40), *STEEL), x=sx, y=-120, z=620))

    # Central throwing arm (z=120..1280)
    parts.append(s3d.at(s3d.material(s3d.box("throwing_arm", 110, 110, 1160), *ARM_WOOD), y=-120, z=120))

    # Salvaged hubcap sling bucket at top (z=1160..1280)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hubcap_sling", 320, 120), *HUBCAP), y=-120, z=1160))

    return s3d.assembly("scrap_catapult_launcher", *parts)
