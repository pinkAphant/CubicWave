"""Undulating sea-serpent carnival float with 3 arched dragon-eel loops."""
import sand3d as s3d

WAVE_BLUE = ("painted_metal", "#0096C7")
EEL_GREEN = ("painted_metal", "#24A148")
FOAM_WHITE = ("painted_metal", "#F0F8FA")
BRASS = ("brass", "#D8A84E")

CHASSIS_W = 3000
CHASSIS_D = 1200


def build():
    parts = []
    # Wave-crest chassis (3000 x 1200 x 320 at z=0)
    chassis = s3d.at(
        s3d.material(s3d.box("wave_chassis", CHASSIS_W, CHASSIS_D, 320), *WAVE_BLUE),
        z=0,
    )
    parts.append(chassis)

    # White foam crest trim along front & rear edges
    for side, sy in [("front", -1), ("rear", 1)]:
        trim = s3d.at(
            s3d.material(s3d.box(f"foam_crest_{side}", CHASSIS_W - 40, 60, 80), *FOAM_WHITE),
            y=sy * (CHASSIS_D // 2 - 30),
            z=320,
        )
        parts.append(trim)

    # 3 arched dragon-eel loops rising to z=2250
    with s3d.facets(12):
        for idx, ex in enumerate([-950, 0, 950]):
            h = 1930 if idx == 1 else 1780
            arch = s3d.at(
                s3d.material(s3d.torus(f"eel_loop_{idx}", 620, 90), *EEL_GREEN),
                x=ex,
                y=0,
                z=320 + h // 2 - 310,
                rx=90,
            )
            parts.append(arch)

            # Brass fin crest on top of each loop
            fin = s3d.at(
                s3d.material(s3d.wedge(f"eel_fin_{idx}", 140, 220, 220, top=20), *BRASS),
                x=ex,
                y=0,
                z=320 + h - 220,
            )
            parts.append(fin)

    return s3d.assembly("wf_carnival_float_sea_serpent", *parts)
