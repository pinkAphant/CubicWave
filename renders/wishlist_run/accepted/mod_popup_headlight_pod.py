"""1980s pop-up headlight assembly with hinged eyelid housing and sealed-beam lamp."""
import sand3d as s3d

PAINT = ("painted_metal", "#C83428")
LIGHT = ("light", "#FFF2C8")
DARK = ("painted_metal", "#1E2024")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    # Base mounting tray seated at z=0
    tray = s3d.at(s3d.material(s3d.box("pod_base_tray", 460, 380, 24), *DARK), z=0)
    parts.append(tray)

    # Fixed lower fascia lip
    fascia = s3d.at(s3d.material(s3d.box("lower_fascia_lip", 460, 24, 60), *PAINT), y=-178, z=24)
    parts.append(fascia)

    # Motor arm connecting tray to tilting pod
    motor_arm = s3d.at(s3d.material(s3d.box("pod_motor_arm", 48, 120, 110), *DARK), y=40, z=24)
    parts.append(motor_arm)

    # Tilting eyelid housing + sealed-beam lamp
    pod_body = s3d.at(s3d.material(s3d.box("eyelid_housing", 440, 260, 140), *PAINT), y=20, z=100)
    pod_lens = s3d.at(s3d.material(s3d.box("sealed_beam_lamp", 380, 20, 96), *LIGHT), y=-116, z=122)
    pod_trim = s3d.at(s3d.material(s3d.box("pod_chrome_trim", 444, 20, 16), *CHROME), y=-116, z=164)
    pod_group = s3d.group("pod_tilt_group", pod_body, pod_lens, pod_trim)
    parts.append(s3d.joint("pod_tilt", pod_group, on=s3d.bbox(motor_arm, "+Z"), kind="revolute", axis="X", range=(0, 55)))

    return s3d.assembly("mod_popup_headlight_pod", *parts)
