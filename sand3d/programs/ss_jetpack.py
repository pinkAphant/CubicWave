"""ss_jetpack — twin-nozzle crew jetpack prop, 500 x 300 x 700 mm, dynamic root.

Chalk saddle frame: 460x60x660 backplate on the -Y face (z 20..680), two
80x60x160 shoulder hooks standing off its back face into the cavity
(x=+-150, z 520..680), and 20 mm full-depth side rails completing the
500 x 300 envelope. Slate harness cross straps and the 200x24x40 teal fuel
gauge are recessed into the backplate face. Twin steel thrusters: d150 nozzle
bells (z 0..60, 8 mm bottom chamfer) flush under d150 cans (z 60..320) at
x=+-140. ONE dynamic rigid body rooted at jetpack_frame (18 kg).
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
STEEL = ("steel", "#a8abb0")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "jetpack_frame",
    "mass_kg": {"jetpack_frame": 18.0},
    "root_extras": {"propRole": "jetpack", "socketType": "prop", "contactDots": []},
    "no_collider": ["jetpack_gauge"],
}


def build():
    # chalk saddle frame: backplate + shoulder hooks + envelope-completing side rails
    backplate = s3d.material(
        s3d.at(s3d.box("jetpack_frame", 460, 60, 660), y=-120, z=20),
        *CHALK, roughness=0.9)
    hooks = s3d.material(
        s3d.at(s3d.box("hook_right", 80, 60, 160), x=150, y=-60, z=520),
        *CHALK, roughness=0.9)
    hooks = s3d.join(hooks, s3d.material(
        s3d.at(s3d.box("hook_left", 80, 60, 160), x=-150, y=-60, z=520),
        *CHALK, roughness=0.9))
    rails = s3d.material(
        s3d.at(s3d.box("rail_right", 20, 298, 680), x=240, y=1, z=20),
        *CHALK, roughness=0.9)
    rails = s3d.join(rails, s3d.material(
        s3d.at(s3d.box("rail_left", 20, 298, 680), x=-240, y=1, z=20),
        *CHALK, roughness=0.9))
    frame = s3d.join(backplate, hooks, rails)

    # recessed gauge pocket + recessed cross-strap pockets (tools overshoot 2 mm)
    frame = s3d.cut(
        frame,
        s3d.at(s3d.box("gauge_pocket", 204, 30, 44), y=-137, z=518),
        s3d.at(s3d.extrude("strap_pocket_a", s3d.rect(420, 20), 54, both=True),
               ry=14, y=-142, z=360),
        s3d.at(s3d.extrude("strap_pocket_b", s3d.rect(420, 20), 54, both=True),
               ry=-14, y=-142, z=360),
    )

    # slate harness cross straps seated 2 mm inside the pocket mouths
    straps = s3d.material(
        s3d.at(s3d.extrude("harness_straps", s3d.rect(400, 10), 50, both=True),
               ry=14, y=-143, z=360), *SLATE)
    straps = s3d.join(straps, s3d.material(
        s3d.at(s3d.extrude("strap_cross", s3d.rect(400, 10), 50, both=True),
               ry=-14, y=-143, z=360), *SLATE))

    # twin steel thrusters: d150 nozzle bells flush under d150 cans at x=+-140
    thrusters = s3d.material(
        s3d.at(s3d.extrude("jetpack_thrusters", s3d.polygon(8, 150), 60), x=-140, y=45),
        *STEEL)
    thrusters = s3d.chamfer(thrusters, 8, "bottom")
    for x, z, h, name in ((-140, 60, 260, "thruster_can_left"),
                          (140, 0, 60, "thruster_bell_right"),
                          (140, 60, 260, "thruster_can_right")):
        piece = s3d.at(s3d.extrude(name, s3d.polygon(8, 150), h), x=x, y=45, z=z)
        if h == 60:
            piece = s3d.chamfer(piece, 8, "bottom")
        thrusters = s3d.join(thrusters, piece)

    # teal fuel gauge recessed into the backplate face
    gauge = s3d.material(
        s3d.at(s3d.box("jetpack_gauge", 200, 24, 40), y=-136, z=520),
        "light", "#19e0cf", emission=1.0)

    return s3d.assembly("ss_jetpack", frame, straps, thrusters, gauge)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_jetpack.glb")
