"""Frosted gingerbread bakery shop with striped candy-cane awning."""
import sand3d as s3d

OAK = ("oak", "#9E6234")
RED = ("plastic", "#D62828")
SNOW = ("snow", "#FAF7F2")
GLOW = ("light", "#FFD166")
PEPPERMINT = ("glossy_plastic", "#2A9D8F")


def build():
    parts = []
    # Cookie base plinth seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("bakery_plinth", 260, 210, 24), *OAK), z=0))
    # Main gingerbread walls (hollowed front window)
    parts.append(s3d.at(s3d.material(s3d.box("bakery_back_wall", 244, 24, 156), *OAK), y=88, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("bakery_left_wall", 24, 190, 156), *OAK), x=-118, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("bakery_right_wall", 24, 190, 156), *OAK), x=118, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("bakery_front_pier_l", 56, 24, 156), *OAK), x=-102, y=-88, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("bakery_front_pier_r", 56, 24, 156), *OAK), x=102, y=-88, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("bakery_front_lintel", 148, 24, 44), *OAK), y=-88, z=136))
    # Warm glowing window pane
    parts.append(s3d.at(s3d.material(s3d.box("bakery_window_glow", 148, 12, 68), *GLOW), y=-88, z=68))
    # Striped candy-cane awning
    parts.append(s3d.at(s3d.material(s3d.box("awning_red", 240, 76, 16), *RED), y=-118, z=136, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("awning_white_stripe", 48, 76, 18), *SNOW), x=-72, y=-118, z=136, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("awning_white_stripe_2", 48, 76, 18), *SNOW), x=72, y=-118, z=136, rx=18))
    # Snow-capped pitched roof
    parts.append(s3d.at(s3d.material(s3d.box("roof_left", 146, 210, 20), *OAK), x=-62, z=180, ry=32))
    parts.append(s3d.at(s3d.material(s3d.box("roof_right", 146, 210, 20), *OAK), x=62, z=180, ry=-32))
    parts.append(s3d.at(s3d.material(s3d.box("roof_snow_cap", 96, 214, 20), *SNOW), z=220))
    # Peppermint wheel trim on front piers
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("peppermint_trim_l", 32, 14), *PEPPERMINT), x=-102, y=-102, z=68, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("peppermint_trim_r", 32, 14), *PEPPERMINT), x=102, y=-102, z=68, rx=90))
    return s3d.assembly("xmas_gingerbread_village_bakery", *parts)
