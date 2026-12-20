"""Hearth-fire cauldron with crossed logs, glowing embers, and stirring ladle."""
import sand3d as s3d

BARK = ("bark", "#4E3624")
EMBER = ("light", "#FF5A1F")
STEEL = ("steel", "#22252A")
OAK = ("oak", "#7D5232")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly, rz) in enumerate([
            (-110, -110, 38),
            (110, -110, -38),
            (-110, 110, -38),
            (110, 110, 38),
        ]):
            log = s3d.at(s3d.material(s3d.cylinder(f"firewood_log_{i}", 56, 320), *BARK), x=lx, y=ly, z=28, rz=rz)
            parts.append(log)

        ember_bed = s3d.at(s3d.material(s3d.cylinder("ember_bed", 240, 48), *EMBER), z=56)
        parts.append(ember_bed)

        for i, (lx, ly) in enumerate([(-105, -60), (105, -60), (0, 105)]):
            leg = s3d.at(s3d.material(s3d.box(f"pot_leg_{i}", 36, 36, 110), *STEEL), x=lx, y=ly, z=84)
            parts.append(leg)

        # Squat 12-facet iron pot with carved cavity
        pot_outer = s3d.at(s3d.material(s3d.cylinder("cauldron_pot", 340, 280), *STEEL), z=180)
        pot_cav = s3d.at(s3d.cylinder("pot_cavity", 296, 250), z=220)
        pot = s3d.cut(pot_outer, pot_cav)
        parts.append(pot)

        rim = s3d.at(s3d.material(s3d.torus("cauldron_rim", 340, 28), *STEEL), z=446)
        parts.append(rim)

        # Oak stirring ladle resting across the rim
        with s3d.facets(6):
            ladle_cup = s3d.at(s3d.material(s3d.cylinder("ladle_cup", 56, 48), *OAK), x=120, y=-40, z=420)
            ladle_shaft = s3d.at(s3d.material(s3d.cylinder("ladle_shaft", 20, 180), *OAK), x=120, y=-40, z=450, ry=24)
            parts.extend([ladle_cup, ladle_shaft])

    return s3d.assembly("sd_cauldron_hearth_embers_kettle", *parts)
