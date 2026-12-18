"""Retro wasteland Eyebot radio-drone on charging stand seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
CHROME = ("chrome", "#CFD6DC")
AMBER = ("light", "#FFAA22")
ALU = ("aluminium", "#969CA2")


def build():
    parts = []
    with s3d.facets(8):
        # Steel dock base seated at z=0
        dock = s3d.at(s3d.material(s3d.cylinder("eyebot_dock_base", 440, 48), *STEEL), z=0)
        cradle = s3d.at(s3d.material(s3d.cylinder("eyebot_cradle_ring", 260, 60), *STEEL), z=48)
        # Chrome spherical hull
        hull = s3d.at(s3d.material(s3d.sphere("eyebot_hull", 320), *CHROME), z=108)
        # Front amber cyclops lens
        lens = s3d.at(s3d.material(s3d.cylinder("eyebot_cyclops_lens", 110, 40), *AMBER), y=-140, z=268, rx=90)
        # Side speaker fins
        fin_l = s3d.at(s3d.material(s3d.box("eyebot_fin_l", 24, 140, 160), *ALU), x=-170, z=188)
        fin_r = s3d.at(s3d.material(s3d.box("eyebot_fin_r", 24, 140, 160), *ALU), x=170, z=188)
        # Swept whip antennas reaching z=960
        ant_l = s3d.at(s3d.material(s3d.cylinder("eyebot_antenna_l", 16, 660), *ALU), x=-80, y=40, z=380, ry=-12)
        ant_r = s3d.at(s3d.material(s3d.cylinder("eyebot_antenna_r", 16, 660), *ALU), x=80, y=40, z=380, ry=12)
        parts.extend([dock, cradle, hull, lens, fin_l, fin_r, ant_l, ant_r])
    return s3d.assembly("robotics_floating_eyebot_sphere", *parts)
