"""Stainless-steel T-bar shower squeegee resting on a suction-cup hook."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C0C8")
RUBBER = ("rubber", "#2C3036")


def build():
    parts = []
    with s3d.facets(8):
        # Suction-cup hook seated at z=0
        cup_base = s3d.at(s3d.cone("suction_cup_base", 42, 14, d2=24), x=-65, z=0)
        cup_stem = s3d.at(s3d.cylinder("suction_cup_stem", 12, 24), x=-65, z=14)
        hook_arm = s3d.at(s3d.cylinder("hook_arm", 12, 48), x=-65, y=24, z=32, rx=-90)
        hook_tip = s3d.at(s3d.cylinder("hook_tip", 12, 28), x=-65, y=24, z=32)
        parts.extend([
            s3d.material(cup_base, *STEEL),
            s3d.material(cup_stem, *STEEL),
            s3d.material(hook_arm, *STEEL),
            s3d.material(hook_tip, *STEEL),
        ])

    # Squeegee handle bar resting across the hook tip
    handle_bar = s3d.at(s3d.box("squeegee_handle_bar", 245, 18, 18), x=0, y=24, z=54)
    # Rubber wiper blade mounted under the handle bar
    wiper_blade = s3d.at(s3d.box("wiper_blade", 235, 10, 24), x=0, y=24, z=30)
    parts.extend([
        s3d.material(handle_bar, *STEEL),
        s3d.material(wiper_blade, *RUBBER),
    ])

    return s3d.assembly("shower_squeegee_hook", *parts)
