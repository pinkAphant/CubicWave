"""1950s rounded chrome-and-red 2-slice pop-up toaster with toast slices (280x180x210 mm)."""
import sand3d as s3d

RED = ("painted_metal", "#C92424")
CHROME = ("chrome", "#DCE2E8")
TOAST = ("oak", "#C68642")


def build():
    parts = []
    # Chrome base plate
    parts.append(s3d.at(s3d.material(s3d.box("chrome_base", 280, 180, 16), *CHROME), z=0))
    # Rounded red shell
    shell = s3d.at(s3d.material(s3d.box("toaster_shell", 260, 160, 150), *RED), z=16)
    shell = s3d.chamfer(shell, 28)
    parts.append(shell)
    # Chrome top trim
    trim = s3d.at(s3d.material(s3d.box("chrome_top_trim", 264, 164, 14), *CHROME), z=166)
    trim = s3d.chamfer(trim, 10)
    parts.append(trim)
    # Two toast slices peeking out the top
    for i, tx in enumerate((-55, 55)):
        parts.append(s3d.at(s3d.material(s3d.box(f"toast_slice_{i}", 70, 22, 46), *TOAST), x=tx, z=164))
    # Chrome side lever
    lever = s3d.at(s3d.material(s3d.box("chrome_lever", 14, 24, 40), *CHROME), x=136, z=100)
    parts.append(lever)
    return s3d.assembly("food_toaster_retro_2slice", *parts)
