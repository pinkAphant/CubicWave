"""Smiling pumpkin-man pedestal candy server holding a cauldron tray."""
import sand3d as s3d

ORANGE = ("ceramic", "#ea580c")
BLACK = ("ceramic", "#181a1e")
GREEN = ("ceramic", "#2e7d32")
GOLD = ("ceramic", "#f59e0b")


def build():
    parts = []
    with s3d.facets(8):
        # Pumpkin-head bust seated at z=0
        bust = s3d.at(
            s3d.material(s3d.sphere("pumpkin_head_bust", 220), *ORANGE),
            z=0,
        )
        parts.append(bust)

        # Carved smiling face (eyes, nose, smiling mouth)
        for sx in (-1, 1):
            eye = s3d.at(
                s3d.material(s3d.box(f"pumpkin_eye_{sx}", 28, 24, 28), *BLACK),
                x=sx * 42,
                y=-96,
                z=118,
            )
            parts.append(eye)
        nose = s3d.at(
            s3d.material(s3d.box("pumpkin_nose", 22, 24, 22), *BLACK),
            y=-102,
            z=92,
        )
        mouth = s3d.at(
            s3d.material(s3d.box("pumpkin_smile", 96, 24, 22), *BLACK),
            y=-96,
            z=52,
        )
        parts.extend([nose, mouth])

        # Stem on top of head
        stem = s3d.at(
            s3d.material(s3d.box("pumpkin_stem", 28, 28, 44), *GREEN),
            z=208,
        )
        parts.append(stem)

        # Wide cauldron tray held out front for party treats
        cauldron = s3d.at(
            s3d.material(s3d.cylinder("cauldron_tray", 140, 56), *BLACK),
            y=-110,
            z=0,
        )
        parts.append(cauldron)

        # Golden candy mound inside cauldron tray
        candy = s3d.at(
            s3d.material(s3d.sphere("candy_mound", 96), *GOLD),
            y=-110,
            z=44,
        )
        parts.append(candy)

    return s3d.assembly("hallow_jackolantern_candy_bowl_stack", *parts)
