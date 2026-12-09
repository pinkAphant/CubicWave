"""Circular 16-gon championship podium with a glowing perimeter rim."""
import sand3d as s3d

STEEL = ('steel', '#383E45')
CYAN = ('light', '#40D8FF')
GOLD = ('brass', '#D6A84C')


def build():
    parts = []
    with s3d.facets(16):
        parts.append(s3d.material(s3d.cylinder('lower_championship_step', 2400, 220), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder('upper_championship_step', 1800, 220), *STEEL), z=220))
        parts.append(s3d.at(s3d.material(s3d.torus('cyan_perimeter_rim', 2320, 40), *CYAN), z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder('center_champion_crest', 420, 40), *GOLD), z=440))
    return s3d.assembly('ev_podium_circular_champ_stage', *parts)
