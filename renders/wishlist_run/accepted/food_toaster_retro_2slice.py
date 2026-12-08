"""1950s rounded chrome-and-red 2-slice pop-up toaster with toast slices."""
import sand3d as s3d

RED = ("painted_metal", "#C92424")
CHROME = ("chrome", "#DCE2E8")
OAK = ("oak", "#C68642")
CRUST = ("oak", "#8D5524")


def build():
    parts = []
    # Rounded chrome base tray seated at z=0
    base = s3d.at(s3d.material(s3d.box("toaster_base", 280, 180, 24), *CHROME), z=0)
    parts.append(base)

    # Red painted metal shell (280 x 180 x 186 at z=24..210)
    shell = s3d.at(s3d.material(s3d.box("toaster_shell", 280, 180, 186), *RED), z=24)
    shell = s3d.chamfer(shell, 24)
    # Two slot cuts on top
    slot_l = s3d.at(s3d.box("slot_l", 140, 32, 30), x=-56, z=184)
    slot_r = s3d.at(s3d.box("slot_r", 140, 32, 30), x=56, z=184)
    shell = s3d.cut(shell, slot_l, slot_r)
    parts.append(shell)

    # Chrome side lever on +X face
    lever_track = s3d.at(s3d.material(s3d.box("lever_track", 12, 24, 96), *CHROME), x=134, z=70)
    lever_knob = s3d.at(s3d.material(s3d.box("lever_knob", 18, 36, 20), *CHROME), x=131, z=130)
    parts.extend([lever_track, lever_knob])

    # Two oak toast slices peeking out of slots
    for i, tx in enumerate([-56, 56]):
        toast = s3d.at(s3d.material(s3d.box(f"toast_slice_{i}", 124, 16, 48), *OAK), x=tx, y=0, z=162)
        parts.append(toast)

    return s3d.assembly("food_toaster_retro_2slice", *parts)
