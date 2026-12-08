"""640x380x140 mm car-audio amplifier and power-capacitor rack."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
CHROME = ("chrome", "#CFD6DC")
DARK = ("plastic", "#22252A")
CYAN = ("light", "#42E8FF")


def build():
    parts = []
    # Finned Class-D amplifier (380 x 380 x 140 at x=-130)
    amp_base = s3d.at(s3d.material(s3d.box("amp_base", 380, 380, 24), *ALU), x=-130, z=0)
    amp_core = s3d.at(s3d.material(s3d.box("amp_core", 340, 340, 96), *DARK), x=-130, z=24)
    parts.extend([amp_base, amp_core])
    for i in range(6):
        fin = s3d.at(s3d.material(s3d.box(f"amp_fin_{i}", 340, 16, 20), *ALU), x=-130, y=-140 + i * 56, z=120)
        parts.append(fin)

    # 2-farad digital capacitor (d=140, h=140 at x=+250)
    with s3d.facets(10):
        cap_body = s3d.at(s3d.material(s3d.cylinder("cap_body", 140, 120), *CHROME), x=250, z=0)
        cap_top = s3d.at(s3d.material(s3d.cylinder("cap_top", 120, 20), *DARK), x=250, z=120)
        parts.extend([cap_body, cap_top])

    # Cyan voltage readout on capacitor front
    readout = s3d.at(s3d.material(s3d.box("cap_readout", 64, 12, 24), *CYAN), x=250, y=-66, z=60)
    parts.append(readout)

    return s3d.assembly("audio_car_amp_capacitor_rack", *parts)
