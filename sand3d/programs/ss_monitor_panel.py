"""ss_monitor_panel: 500 x 80 x 400 wall monitor, 8 kg dynamic prop, 2 parts.

monitor_frame (slate bezel, 500 x 66 x 400, y in [-26, +40]) carries the mass,
back flush at y +40; monitor_screen (light teal #17d6c6, 460 x 14 x 360,
z 20..380) is proud 14 of the bezel front and its face defines the envelope
front y -40. No bracket — the back is flush. No cuts.
"""
import sand3d as s3d

SLATE = ("painted_metal", "#23282D")
SCREEN = ("light", "#17d6c6")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "monitor_frame",
    "mass_kg": {"monitor_frame": 8.0},
    "root_extras": {
        "propRole": "monitor_panel",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": ["monitor_screen"],
}


def build():
    frame = s3d.material(
        s3d.at(s3d.box("monitor_frame", 500, 66, 400), y=7, z=0), *SLATE
    )
    screen = s3d.material(
        s3d.at(s3d.box("monitor_screen", 460, 14, 360), y=-33, z=20),
        *SCREEN, emission=0.9,
    )
    return s3d.assembly("ss_monitor_panel", frame, screen)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_monitor_panel_0.5x0.08x0.4.glb")
