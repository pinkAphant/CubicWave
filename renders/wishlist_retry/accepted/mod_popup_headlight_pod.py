"""1980s pop-up headlight assembly with hinged eyelid housing and sealed-beam lamp."""
import sand3d as s3d

PAINT = ("painted_metal", "#C83428")
BEAM = ("light", "#FFF2C8")
DARK = ("painted_metal", "#1E2024")
CHROME = ("chrome", "#D4DCE0")


def build():
    parts = []
    # Base mounting tray seated at z=0
    tray = s3d.at(s3d.material(s3d.box("pod_base_tray", 460, 380, 24), *DARK), z=0)
    parts.append(tray)

    # Fixed lower fascia lip
    fascia = s3d.at(s3d.material(s3d.box("lower_fascia_lip", 460, 24, 60), *PAINT), y=-178, z=24)
    parts.append(fascia)

    # Stationary side cheeks
    for side, sx in [("left", -218), ("right", 218)]:
        cheek = s3d.at(s3d.material(s3d.box(f"pod_cheek_{side}", 24, 380, 140), *PAINT), x=sx, z=24)
        parts.append(cheek)

    # Hinged eyelid hood + rectangular sealed-beam lamp + motor arm
    hood = s3d.at(s3d.material(s3d.box("eyelid_hood", 412, 380, 28), *PAINT), z=164)
    lamp_frame = s3d.at(s3d.material(s3d.box("lamp_bezel", 380, 24, 116), *CHROME), y=-182, z=44)
    beam = s3d.at(s3d.material(s3d.box("sealed_beam_lens", 340, 16, 88), *BEAM), y=-188, z=58)
    motor_arm = s3d.at(s3d.material(s3d.box("lift_motor_arm", 24, 24, 140), *DARK), x=160, y=80, z=24)
    pod_grp = s3d.group("pod_tilt_group", hood, lamp_frame, beam, motor_arm)
    parts.append(s3d.joint("pod_tilt", pod_grp, on=s3d.bbox(tray, "+Y+Z"), kind="revolute", axis="X", range=(0, 55)))

    return s3d.assembly("mod_popup_headlight_pod", *parts)
