"""Two-tier timber bon-odori yagura drum tower with bunting."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
RED = ("fabric", "#D62424")
WHITE = ("fabric", "#F2EFE6")
DARK = ("oak", "#4A301C")

W, D, H = 2200, 2200, 2850


def build():
    parts = []
    # Braced pine scaffolding base at z=0
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 2200, 2200, 120), *PINE), z=0))
    for sx in (-960, 960):
        for sy in (-960, 960):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 120, 120, 2560), *PINE), x=sx, y=sy, z=120))

    # Mid tier deck + red/white striped bunting skirt
    parts.append(s3d.at(s3d.material(s3d.box("mid_deck", 2080, 2080, 90), *PINE), z=1280))
    for i, bx in enumerate((-720, -240, 240, 720)):
        mat = RED if i % 2 == 0 else WHITE
        parts.append(s3d.at(s3d.material(s3d.box(f"bunting_{i}", 220, 30, 320), *mat), x=bx, y=-1050, z=1080))
        parts.append(s3d.at(s3d.material(s3d.box(f"bunting_b_{i}", 220, 30, 320), *mat), x=bx, y=1050, z=1080))

    # Top taiko platform + roof cap at z=2850
    parts.append(s3d.at(s3d.material(s3d.box("top_deck", 2160, 2160, 100), *PINE), z=2120))
    parts.append(s3d.at(s3d.material(s3d.box("taiko_drum", 680, 680, 520), *DARK), z=2220))
    parts.append(s3d.at(s3d.material(s3d.wedge("roof_cap", 2200, 2200, 210, top=520), *DARK), z=2640))

    return s3d.assembly("wf_jp_yagura_festival_tower", *parts)
