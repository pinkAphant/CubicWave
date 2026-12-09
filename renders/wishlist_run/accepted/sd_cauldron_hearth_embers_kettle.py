"""Hearth-fire cauldron with crossed logs, glowing embers, and stirring ladle."""
import sand3d as s3d

BARK = ("bark", "#4E3624")
EMBER = ("light", "#FF5A1F")
STEEL = ("steel", "#22252A")
OAK = ("oak", "#7D5232")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly, rz) in enumerate(((-110, -90, 24), (110, -90, -24), (-90, 110, -20), (90, 110, 20))):
            log = s3d.at(s3d.material(s3d.cylinder(f"firewood_log_{i}", 56, 340), *BARK), x=lx, y=ly, z=28, rz=rz)
            parts.append(log)

        ember_bed = s3d.at(s3d.material(s3d.cylinder("glowing_ember_bed", 260, 44), *EMBER), z=42)
        parts.append(ember_bed)

        with s3d.facets(12):
            pot_outer = s3d.at(s3d.material(s3d.cylinder("cauldron_pot", 340, 260), *STEEL), z=86)
            pot_cav = s3d.at(s3d.cylinder("cauldron_cavity", 290, 220), z=126)
            pot = s3d.cut(pot_outer, pot_cav)
            parts.append(pot)

            for i, (lx, ly) in enumerate(((-110, -110), (110, -110), (0, 130))):
                leg = s3d.at(s3d.material(s3d.cylinder(f"pot_leg_{i}", 44, 96), *STEEL), x=lx, y=ly, z=0)
                parts.append(leg)

            ladle_shaft = s3d.at(s3d.material(s3d.cylinder("ladle_shaft", 24, 320), *OAK), x=60, y=20, z=140, ry=-18)
            ladle_cup = s3d.at(s3d.material(s3d.cylinder("ladle_cup", 76, 56), *OAK), x=140, y=20, z=110)
            parts.extend([ladle_shaft, ladle_cup])

    return s3d.assembly("sd_cauldron_hearth_embers_kettle", *parts)
