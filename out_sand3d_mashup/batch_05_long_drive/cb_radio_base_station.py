"""Heavy desktop base-station CB radio console with twin illuminated VU meters and desk mic (440x295x225 mm)."""
import sand3d as s3d

CASE = ("painted_metal", "#383C42")
FACE = ("brushed_steel", "#B2B8BE")
METER = ("light", "#FFCC55")
BLACK = ("plastic", "#1E2024")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("console", 340, 260, 145), *CASE), x=-45, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("faceplate", 330, 16, 132), *FACE), x=-45, y=-132, z=16))
    # Twin glowing amber VU meters
    for mx in (-145, -65):
        parts.append(s3d.at(s3d.material(s3d.box(f"vu_{mx}", 64, 8, 42), *METER), x=mx, y=-140, z=84))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_dial", 52, 22), *BLACK), x=55, y=-142, z=86, rx=90))
        for kx in (-155, -95, -35, 25, 85):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"sw_{kx}", 20, 18), *BLACK), x=kx, y=-140, z=36, rx=90))
    # Standalone desk lollipop microphone beside console
    parts.append(s3d.at(s3d.material(s3d.box("mic_base", 92, 115, 26), *BLACK), x=175, y=-40, z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mic_neck", 14, 155), *FACE), x=175, y=-40, z=26))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mic_head", 58, 34), *FACE), x=175, y=-56, z=190, rx=90))
    asm = s3d.assembly("cb_radio_base_station", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
