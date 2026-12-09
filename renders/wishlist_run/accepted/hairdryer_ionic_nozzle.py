"""215x84x245 mm ionic pistol-grip hairdryer standing on a counter cradle."""
import sand3d as s3d

PLASTIC = ("plastic", "#282A2E")
BODY = ("painted_metal", "#383E4A")
COPPER = ("copper", "#C87A54")


def build():
    parts = []
    with s3d.facets(20):
        # Counter cradle seated flush at z=0
        cradle = s3d.at(s3d.material(s3d.box("counter_cradle", 110, 84, 18), *PLASTIC), x=20, z=0)
        parts.append(cradle)

        # Pistol grip handle
        grip = s3d.at(s3d.material(s3d.box("pistol_grip", 42, 36, 115), *PLASTIC), x=42, z=18)
        parts.append(grip)

        # Matte barrel (axis along X)
        barrel = s3d.at(
            s3d.material(s3d.cylinder("dryer_barrel", 76, 155), *BODY),
            x=-95, y=0, z=170, ry=90,
        )
        parts.append(barrel)

        # Copper rear grille
        grille = s3d.at(
            s3d.material(s3d.cylinder("rear_grille", 72, 14), *COPPER),
            x=60, y=0, z=170, ry=90,
        )
        parts.append(grille)

        # Flat concentrator nozzle
        nozzle = s3d.at(s3d.material(s3d.box("concentrator_nozzle", 32, 76, 28), *PLASTIC), x=-110, z=156)
        parts.append(nozzle)

    return s3d.assembly("hairdryer_ionic_nozzle", *parts)
