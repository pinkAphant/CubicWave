"""Vice City C12 beach_pastel stucco balcony with fluted fascia and chrome rail."""
import sand3d as s3d

STUCCO_BLUE = ("painted_metal", "#8EC5E8")
STUCCO_BEIGE = ("painted_metal", "#E8D5B5")
CHROME = ("chrome", "#D8E0E6")
CONCRETE = ("concrete", "#D4C8B8")

WIDTH = 750
DEPTH = 1050
HEIGHT = 2000


def build():
    parts = []
    # Concrete base slab seated at z=0
    slab = s3d.at(s3d.material(s3d.box("balcony_slab", WIDTH, DEPTH, 120), *CONCRETE), z=0)
    parts.append(slab)

    # Curved Art Deco stucco parapet wall (z=120..920)
    parapet = s3d.at(s3d.material(s3d.box("stucco_parapet", WIDTH, 160, 800), *STUCCO_BEIGE), y=-DEPTH // 2 + 80, z=120)
    parts.append(parapet)

    # Fluted fascia columns along front parapet
    for i, fx in enumerate((-280, -140, 0, 140, 280)):
        flute = s3d.at(s3d.material(s3d.box(f"fluted_fascia_{i}", 48, 32, 760), *STUCCO_BLUE), x=fx, y=-DEPTH // 2 + 12, z=140)
        parts.append(flute)

    # Chrome top rail (z=920..960) + vertical balusters up to z=2000
    top_rail = s3d.at(s3d.material(s3d.box("chrome_top_rail", WIDTH - 40, 48, 40), *CHROME), y=-DEPTH // 2 + 80, z=920)
    parts.append(top_rail)
    for i, bx in enumerate((-320, -160, 0, 160, 320)):
        bal = s3d.at(s3d.material(s3d.box(f"chrome_baluster_{i}", 24, 24, 1040), *CHROME), x=bx, y=-DEPTH // 2 + 80, z=960)
        parts.append(bal)

    return s3d.assembly("vice_beach_stucco_balcony", *parts)
