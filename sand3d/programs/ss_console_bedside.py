"""ss_console_bedside: 400 x 300 x 500 bedside console, 12 kg dynamic prop.

bedside_body (chalk, 400 x 286 x 440, y in [-136, +150]) carries the mass;
bedside_top (slate, 400 x 286 x 60, 6 mm chamfered top) caps it at z 440..500.
bedside_screen (light teal #17d6c6, 240 x 14 x 100, z 200..300) is proud 14 of
the body front and its face defines the envelope front y -150. Stacked bands,
no cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
SCREEN = ("light", "#17d6c6")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "bedside_body",
    "mass_kg": {"bedside_body": 12.0},
    "root_extras": {
        "propRole": "bedside_console",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": ["bedside_screen"],
}


def build():
    body = s3d.material(
        s3d.at(s3d.box("bedside_body", 400, 286, 440), y=7, z=0), *CHALK, roughness=0.9
    )
    top = s3d.material(
        s3d.at(s3d.chamfer(s3d.box("bedside_top", 400, 286, 60), 6, "top side"),
               y=7, z=440),
        *SLATE,
    )
    screen = s3d.material(
        s3d.at(s3d.box("bedside_screen", 240, 14, 100), y=-143, z=200),
        *SCREEN, emission=0.9,
    )
    return s3d.assembly("ss_console_bedside", body, top, screen)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_console_bedside_0.4x0.3x0.5.glb")
