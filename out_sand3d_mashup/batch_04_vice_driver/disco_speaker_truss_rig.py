"""Roller-rink truss-framed twin-cabinet speaker rig (1180x560x1720mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#262A32")
TRIM = ("chrome", "#C8D0D8")
NEON = ("light", "#FFE45E")
CONE = ("rubber", "#14161A")
STEEL = ("steel", "#2D323A")


def build():
    parts = []
    # Aluminium lighting-truss frame holding twin disco PA cabinets
    parts.append(s3d.at(s3d.material(s3d.box("base_plate_1", 240, 560, 40), *STEEL), x=-520))
    parts.append(s3d.at(s3d.material(s3d.box("truss_post_2", 90, 90, 1620), *TRIM), x=-520, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("base_plate_3", 240, 560, 40), *STEEL), x=520))
    parts.append(s3d.at(s3d.material(s3d.box("truss_post_4", 90, 90, 1620), *TRIM), x=520, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("top_truss_5", 1140, 110, 110), *TRIM), z=1600))
    parts.append(s3d.at(s3d.material(s3d.box("spk_cab_6", 440, 400, 740), *CAB), x=-250, z=720))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_7", 280, 24), *CONE), x=-250, y=-198, z=960, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("tweeter_8", 220, 24, 110), *NEON), x=-250, y=-198, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("spk_cab_9", 440, 400, 740), *CAB), x=250, z=720))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_10", 280, 24), *CONE), x=250, y=-198, z=960, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("tweeter_11", 220, 24, 110), *NEON), x=250, y=-198, z=1320))
    parts.append(s3d.at(s3d.material(s3d.cylinder("par_can_12", 110, 140), *NEON), x=-360, y=-100, z=1560, rx=-25))
    parts.append(s3d.at(s3d.material(s3d.cylinder("par_can_13", 110, 140), *NEON), y=-100, z=1560, rx=-25))
    parts.append(s3d.at(s3d.material(s3d.cylinder("par_can_14", 110, 140), *NEON), x=360, y=-100, z=1560, rx=-25))
    return s3d.assembly("disco_speaker_truss_rig", *parts)
