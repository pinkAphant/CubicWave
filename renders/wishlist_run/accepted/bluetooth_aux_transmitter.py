"""48x48x16 mm square Bluetooth audio transmitter puck with chrome 3.5 mm plug."""
import sand3d as s3d

PLASTIC = ("plastic", "#32363E")
CHROME = ("chrome", "#D6DCE2")
LED = ("light", "#4C8DFF")


def build():
    parts = []
    # 48x48x12 mm square transmitter puck seated at z=0
    puck = s3d.at(s3d.material(s3d.box("transmitter_puck", 48, 48, 12), *PLASTIC), z=0)
    parts.append(puck)

    # Multi-function center button (top at z=16)
    with s3d.facets(8):
        btn = s3d.at(s3d.material(s3d.cylinder("center_button", 14, 4), *PLASTIC), z=12)
        parts.append(btn)

    # Pairing LED on top corner
    led = s3d.at(s3d.material(s3d.box("pairing_led", 6, 6, 4), *LED), x=16, y=16, z=12)
    parts.append(led)

    # Chrome 3.5 mm plug protruding from -Y side (total Y = 48 mm)
    with s3d.facets(8):
        plug = s3d.at(
            s3d.material(s3d.cylinder("aux_plug", 8, 16), *CHROME),
            y=-16, z=6, rx=90,
        )
        parts.append(plug)

    return s3d.assembly("bluetooth_aux_transmitter", *parts)
