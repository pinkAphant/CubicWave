"""Raw carved Himalayan pink salt crystal lamp on wooden base (150x150x220mm)."""
import sand3d as s3d

OAK = ("oak", "#6E4427")
SALT = ("light", "#FF8C5A")


def build():
    with s3d.facets(8):
        plinth = s3d.at(s3d.material(s3d.cylinder("oak_plinth", 150, 24), *OAK), z=0)
        crystal = s3d.at(s3d.material(s3d.cone("salt_crystal", 110, 196, d2=48), *SALT), z=24)
    return s3d.assembly("cozy_salt_lamp_himalayan_rock", plinth, crystal)
