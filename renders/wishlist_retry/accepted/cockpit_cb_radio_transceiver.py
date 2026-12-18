"""190x240x76 mm trucker dashboard CB radio with coiled mic seated at z=0."""
import sand3d as s3d

CHASSIS = ("painted_metal", "#242628")
FACE = ("chrome", "#cfd6dc")
LED = ("light", "#ff6828")
KNOB = ("plastic", "#141416")
MIC = ("rubber", "#222226")


def build():
    parts = []
    chassis = s3d.material(s3d.box("cb_chassis", 190, 240, 76), *CHASSIS)
    chassis = s3d.at(chassis, z=0)
    parts.append(chassis)
    face = s3d.material(s3d.box("chrome_faceplate", 166, 12, 52), *FACE)
    face = s3d.at(face, y=-124, z=12)
    parts.append(face)
    with s3d.facets(8):
        for i in range(4):
            knob = s3d.material(s3d.cylinder(f"chrome_knob_{i}", 18, 14), *FACE)
            knob = s3d.at(knob, x=-54 + i * 36, y=-130, z=24, rx=90)
            parts.append(knob)
    led = s3d.material(s3d.box("channel_led", 24, 10, 12), *LED)
    led = s3d.at(led, x=56, y=-132, z=44)
    parts.append(led)
    with s3d.facets(10):
        mic = s3d.material(s3d.cylinder("hand_mic", 34, 88), *MIC)
        mic = s3d.at(mic, x=112, y=40, z=17)
        parts.append(mic)
    return s3d.assembly("cockpit_cb_radio_transceiver", *parts)
