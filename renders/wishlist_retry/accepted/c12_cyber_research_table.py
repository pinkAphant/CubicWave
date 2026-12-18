"""Electric violet and chrome C12 cyber research table with drafting lamp."""
import sand3d as s3d

VIOLET = ("painted_metal", "#7B2CBF")
CHROME = ("chrome", "#CFD4DA")
DARK = ("painted_metal", "#23252A")
BULB = ("light", "#FFE49A")
GLASS = ("glass", "#B8E8FF")

W, D, H = 1500, 800, 1000


def build():
    parts = []
    for sx in (-690, 690):
        for sy in (-340, 340):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 800), *CHROME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1320, 620, 30), *DARK), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", W, D, 60), *VIOLET), z=800))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_trim", W - 20, D - 20, 12), *CHROME), z=850))

    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_stem", 24, 220), *CHROME), x=-520, y=220, z=860))
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 180, 110, d2=50), *VIOLET), x=-520, y=220, z=1080))
        parts.append(s3d.at(s3d.material(s3d.sphere("lamp_bulb", 48), *BULB), x=-520, y=220, z=1060))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mag_post", 24, 500), *CHROME), x=480, y=220, z=860))
        parts.append(s3d.at(s3d.material(s3d.box("mag_arm", 320, 24, 24), *CHROME), x=340, y=220, z=1340))
        parts.append(s3d.at(s3d.material(s3d.torus("mag_lens", 140, 24), *VIOLET), x=180, y=220, z=1260, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mag_glass", 116, 10), *GLASS), x=180, y=220, z=1260, rx=90))

    parts.append(s3d.at(s3d.material(s3d.box("parts_tray", 300, 200, 40), *DARK), x=420, y=-180, z=860))
    return s3d.assembly("c12_cyber_research_table", *parts)
