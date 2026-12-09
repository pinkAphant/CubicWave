"""monster_trophy_dragon_skull — 980x1180x1120 mm horned dragon skull trophy."""
import sand3d as s3d

MARBLE = ("marble", "#343840")
BONE = ("plastic", "#DFD8C8")
DARK = ("plastic", "#23262B")


def build():
    parts = []
    with s3d.facets(8):
        # museum pedestal seated at z=0
        plinth = s3d.at(s3d.material(s3d.box("museum_plinth", 560, 560, 420), *MARBLE), z=0)
        cap = s3d.at(s3d.material(s3d.box("plinth_cap", 640, 640, 60), *MARBLE), z=420)
        parts += [plinth, cap]

        # dragon cranium: snout wedge + cranium dome + brow ridges
        snout = s3d.at(s3d.material(s3d.wedge("dragon_snout", 260, 560, 240), *BONE),
                       y=-260, z=560)
        cranium = s3d.at(s3d.material(s3d.sphere("dragon_cranium", 420), *BONE),
                         y=120, z=520)
        brow_l = s3d.at(s3d.material(s3d.box("brow_ridge_l", 90, 200, 90), *BONE),
                        x=-150, y=-40, z=760, ry=12)
        brow_r = s3d.at(s3d.material(s3d.box("brow_ridge_r", 90, 200, 90), *BONE),
                        x=150, y=-40, z=760, ry=-12)
        parts += [snout, cranium, brow_l, brow_r]

        # eye sockets
        for sx in (-1, 1):
            socket = s3d.at(s3d.material(s3d.sphere(f"eye_socket_{sx}", 110), *DARK),
                            x=sx * 130, y=-60, z=640)
            parts.append(socket)

        # swept horns: 4-segment chains rising from the brow
        for sx in (-1, 1):
            horn_pts = [(sx * 170, 60, 800), (sx * 260, 140, 900),
                        (sx * 330, 260, 980), (sx * 360, 400, 1040)]
            for i in range(3):
                seg = s3d.material(s3d.box(f"horn_{sx}_{i}", 70 - i * 12, 70 - i * 12, 160), *BONE)
                parts.append(s3d.at(seg, *horn_pts[i], rz=sx * 30))

        # jagged fangs along the snout tip
        for i, fx in enumerate((-90, -30, 30, 90)):
            fang = s3d.at(s3d.material(s3d.cone(f"fang_{i}", 40, 110), *BONE),
                          x=fx, y=-520, z=560)
            parts.append(fang)

    return s3d.assembly("monster_trophy_dragon_skull", *parts)
