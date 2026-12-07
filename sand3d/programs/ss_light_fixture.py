"""ss_light_fixture — 800 x 200 x 200 ceiling light bar.

Slate shroud (800x200x200, 8 mm chamfered vertical edges, two 60x200x40 mount
tabs joined flush inside the envelope at the top ends) with a 764x160x30
channel cut into the bottom face; the 760x140x24 cool-white emitter sits flush
in the channel (bottom plane, 2 mm side clearance), collider-free.
"""
import sand3d as s3d

SLATE = ("painted_metal", "#23282D")

PIECE_META = {"no_collider": ["fixture_emitter"]}


def build():
    shroud = s3d.material(s3d.box("fixture_shroud", 800, 200, 200), *SLATE)
    for x in (370, -370):                        # mount tabs, flush inside the envelope
        shroud = s3d.join(shroud, s3d.material(
            s3d.at(s3d.box(f"mount_tab_{'r' if x > 0 else 'l'}", 60, 200, 40),
                   x=x, z=160), *SLATE))
    shroud = s3d.chamfer(shroud, 8, "side")
    # bottom channel: cut tool overshoots the bottom face by 2 mm
    shroud = s3d.cut(shroud, s3d.at(s3d.box("light_channel", 764, 164, 32), z=-2))

    emitter = s3d.material(
        s3d.box("fixture_emitter", 760, 140, 24),
        "light", "#E8F4FF", emission=1.2)

    return s3d.assembly("ss_light_fixture", shroud, emitter)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_light_fixture.glb")
