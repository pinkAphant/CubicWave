"""Chunky faceted marshmallow oval bubblegum-pink axolotl squishy plushie."""
import sand3d as s3d

PINK = ("velvet", "#F2A8C2")
CREAM_PINK = ("velvet", "#F8D2E0")
MAGENTA = ("velvet", "#E65A8A")
BLACK = ("plastic", "#1E2025")


def build():
    parts = []
    # Plump 12-gon pastel-pink oval body seated flat at z=0 (220 x 204 x 250)
    with s3d.facets(12):
        r0 = s3d.at(s3d.ellipse(174, 156), z=0)
        r1 = s3d.at(s3d.ellipse(226, 206), z=94)
        r2 = s3d.at(s3d.ellipse(188, 174), z=190)
        r3 = s3d.at(s3d.ellipse(104, 96), z=250)
        body = s3d.material(s3d.loft("axolotl_oval_body", r0, r1, r2, r3), *PINK)
        parts.append(body)

    with s3d.facets(8):
        # Paler cream-pink belly patch
        belly = s3d.at(
            s3d.material(s3d.sphere("axolotl_belly", 132), *CREAM_PINK),
            y=-42,
            z=32,
        )
        # Stubby rounded side flippers
        for side, sx in [("left", -104), ("right", 104)]:
            flipper = s3d.at(
                s3d.material(s3d.sphere(f"axolotl_flipper_{side}", 34), *PINK),
                x=sx,
                y=-14,
                z=80,
            )
            parts.append(flipper)
        # Flat finned tail nub behind (+Y reaching total Y=230)
        tail = s3d.at(
            s3d.material(s3d.box("axolotl_tail_fin", 24, 56, 74), *MAGENTA),
            y=94,
            z=44,
        )
        parts.extend([belly, tail])

    # 6 thick coral-magenta feathery gill plumes radiating 3 per cheek (width 290 mm)
    with s3d.facets(6):
        for side, sx_sign in [("left", -1), ("right", 1)]:
            for g_idx, (gz, ang) in enumerate([(130, 70), (168, 90), (204, 110)], start=1):
                plume = s3d.at(
                    s3d.material(s3d.cylinder(f"axolotl_gill_{side}_{g_idx}", 22, 68), *MAGENTA),
                    x=sx_sign * 77,
                    y=-10,
                    z=gz,
                    ry=sx_sign * ang,
                )
                parts.append(plume)

        # Glossy black bead eyes (embedded into body)
        for side, sx in [("left", -42), ("right", 42)]:
            eye = s3d.at(
                s3d.material(s3d.sphere(f"axolotl_eye_{side}", 18), *BLACK),
                x=sx,
                y=-86,
                z=166,
            )
            parts.append(eye)

    return s3d.assembly("plush_squish_axolotl", *parts)
