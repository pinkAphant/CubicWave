"""Stainless-steel T-bar shower squeegee with rubber wiper blade on suction hook."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C0C8")
RUBBER = ("rubber", "#2C3036")


def build():
    # Suction-cup hook seated at z=0
    with s3d.facets(8):
        cup_base = s3d.at(s3d.material(s3d.cone("suction_cup_base", 48, 16, d2=24), *STEEL), x=-82, z=0)
        cup_stem = s3d.at(s3d.material(s3d.cylinder("suction_cup_stem", 12, 24), *STEEL), x=-82, z=16)
        cup_hook = s3d.at(s3d.material(s3d.box("suction_cup_hook", 14, 14, 36), *STEEL), x=-82, z=40)

    # Vertical T-bar handle shaft
    with s3d.facets(8):
        handle = s3d.at(s3d.material(s3d.cylinder("squeegee_handle", 22, 148), *STEEL), x=-82, z=68)

    # Horizontal T-bar head + rubber wiper blade
    with s3d.facets(8):
        t_bar = s3d.at(s3d.material(s3d.cylinder("t_bar_head", 20, 245), *STEEL), x=-204, y=-10, z=168, ry=90)
        blade = s3d.at(s3d.material(s3d.box("wiper_blade", 220, 12, 22), *RUBBER), x=-82, y=-10, z=146)

    return s3d.assembly(
        "shower_squeegee_hook",
        cup_base,
        cup_stem,
        cup_hook,
        handle,
        t_bar,
        blade,
    )
