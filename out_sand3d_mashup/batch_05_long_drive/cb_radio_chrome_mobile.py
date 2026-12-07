"""Classic chrome-bezel 40-channel trucker mobile CB radio transceiver with handset mic (275x230x85 mm)."""
import sand3d as s3d

CASE = ("painted_metal", "#24262A")
CHROME = ("chrome", "#CFD6DC")
LED = ("light", "#FF4228")
MIC = ("plastic", "#1E2022")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("chassis", 195, 225, 68), *CASE), x=-35, z=8))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_bezel", 202, 18, 72), *CHROME), x=-35, y=-112, z=6))
    # S-meter window + channel LED display + 4 tuning knobs
    parts.append(s3d.at(s3d.material(s3d.box("s_meter", 52, 8, 30), *LED), x=-95, y=-122, z=32))
    parts.append(s3d.at(s3d.material(s3d.box("ch_led", 32, 8, 24), *LED), x=-35, y=-122, z=36))
    with s3d.facets(12):
        for kx in (4, 34, 64):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"knob_{kx}", 22, 18), *CHROME), x=kx - 15, y=-120, z=36, rx=90))
    # Rubber feet
    for sx in (-110, 40):
        for sy in (-80, 80):
            parts.append(s3d.at(s3d.material(s3d.box(f"ft_{sx}_{sy}", 24, 24, 8), *MIC), x=sx, y=sy, z=0))
    # Detachable black palm microphone resting alongside
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("hand_mic", 62, 102, 46), *MIC), 10), x=105, y=-20, z=0))
    asm = s3d.assembly("cb_radio_chrome_mobile", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
