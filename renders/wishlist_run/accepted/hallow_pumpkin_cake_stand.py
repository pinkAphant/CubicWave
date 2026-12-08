"""Ceramic pumpkin-stem cake stand with spiderweb cake at z=0 (290x290x240 mm)."""
import sand3d as s3d

OAK = ("oak", "#5C3A21")
CERAMIC = ("ceramic", "#EA580C")
CAKE = ("plastic", "#1E2226")
WEB = ("plastic", "#F5F5F0")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_foot", 150, 24), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_stem", 60, 100), *OAK), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_platter", 290, 24), *CERAMIC), z=124))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cake_layer_low", 220, 50), *CAKE), z=148))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cake_layer_top", 160, 42), *CAKE), z=198))
        parts.append(s3d.at(s3d.material(s3d.cylinder("web_icing_disc", 164, 10), *WEB), z=230))
    return s3d.assembly("hallow_pumpkin_cake_stand", *parts)
