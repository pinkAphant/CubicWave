import sand3d as s3d

OAK = ("oak", "#7a4e2d")
VELVET = ("velvet", "#ea580c")
STRAW = ("pine", "#e6c15a")
PUMPKIN = ("plastic", "#f59e0b")
BLACK = ("plastic", "#141414")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crossed_oak_post", 48, 1180), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crossed_oak_arms", 40, 480), *OAK), x=-240, z=920, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("tattered_velvet_tunic", 220, 420, d2=140), *VELVET), z=500))
        parts.append(s3d.at(s3d.material(s3d.cylinder("straw_collar", 100, 90), *STRAW), z=900))
        parts.append(s3d.at(s3d.material(s3d.sphere("smiling_pumpkin_face", 180), *PUMPKIN), z=970))
        parts.append(s3d.at(s3d.material(s3d.sphere("pumpkin_eye_left", 24), *BLACK), x=-35, y=-78, z=1060))
        parts.append(s3d.at(s3d.material(s3d.sphere("pumpkin_eye_right", 24), *BLACK), x=35, y=-78, z=1060))
        parts.append(s3d.at(s3d.material(s3d.sphere("pumpkin_smile", 30), *BLACK), y=-82, z=1010))
    return s3d.assembly("thx_scarecrow_stake_garden", *parts)
