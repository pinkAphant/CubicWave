"""mon_civic_flagpole_plaza — 1200x1200x8800 mm municipal plaza flagpole.

Stepped octagonal concrete anchor plinth, tapered 10-facet aluminium pole with
halyard cleat collar, gilded brass finial sphere, and a faceted billowing fabric
municipal banner on a real revolute wind-pivot joint (flag_flutter, axis Z).
"""
import sand3d as s3d

CONCRETE = ("concrete", "#8f8f88")
ALUM = ("aluminium", "#b9c0c8")
BRASS = ("brass", "#d8a84e")
FABRIC = ("fabric", "#22633a")
STEEL = ("steel", "#4c525a")


def build():
    with s3d.facets(8):
        base_lo = s3d.material(s3d.at(s3d.cylinder("plinth_step_low", 1200, 300), z=0), *CONCRETE)
        base_hi = s3d.material(s3d.at(s3d.cylinder("plinth_step_high", 800, 220), z=300), *CONCRETE)

    with s3d.facets(10):
        pole = s3d.material(
            s3d.at(s3d.cone("flagpole_mast", 180, 8120, d2=90), z=520), *ALUM)
        finial = s3d.material(s3d.at(s3d.sphere("brass_finial", 200), z=8600), *BRASS)

    # halyard cleat collar + cleat horn low on the mast
    with s3d.facets(10):
        collar = s3d.material(s3d.at(s3d.cylinder("halyard_collar", 220, 70), z=1400), *ALUM)
    cleat = s3d.at(s3d.box("halyard_cleat", 40, 60, 160), y=-125, z=1350)
    cleat = s3d.material(cleat, *STEEL)

    # billowing faceted municipal banner (980 wide x 40 thick x 1600 tall)
    banner = s3d.loft(
        "municipal_banner",
        s3d.at(s3d.rect(980, 40), y=65, z=6600),
        s3d.at(s3d.rect(980, 40), y=125, z=7400),
        s3d.at(s3d.rect(980, 40), y=65, z=8200),
    )
    banner = s3d.material(banner, *FABRIC)
    # standoff arms tying the banner to the mast
    arms = []
    for az in (6720, 8120):
        a = s3d.at(s3d.box(f"banner_arm_{az}", 60, 130, 60), y=45, z=az)
        arms.append(s3d.material(a, *STEEL))
    flag = s3d.group("flag_leaf", banner, *arms)

    s3d.joint("flag_flutter", flag, on=s3d.bbox(pole, "+X"),
              kind="revolute", axis="Z", range=(-180, 180))

    return s3d.assembly(
        "mon_civic_flagpole_plaza", base_lo, base_hi, pole, finial, collar, cleat, flag)
