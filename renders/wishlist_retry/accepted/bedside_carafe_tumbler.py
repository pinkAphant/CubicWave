"""Clear bedside water carafe with a flared inverted tumbler dust cap."""
import sand3d as s3d

GLASS = ("glass", "#E6F4FA")
WATER = ("water", "#C8EAF5")


def build():
    with s3d.facets(8):
        carafe_profile = s3d.poly([
            (0, 0), (44, 0), (48, 12), (48, 112), (42, 132),
            (24, 150), (24, 178), (18, 178), (18, 150),
            (36, 128), (42, 110), (42, 14), (0, 10),
        ])
        carafe = s3d.at(s3d.material(s3d.revolve("clear_carafe", carafe_profile), *GLASS), z=0)
        water = s3d.at(s3d.material(s3d.cylinder("carafe_water", 82, 108), *WATER), z=10)
        tumbler_profile = s3d.poly([
            (0, 178), (24, 178), (48, 215), (42, 215), (18, 184), (0, 184),
        ])
        tumbler = s3d.at(s3d.material(s3d.revolve("inverted_flared_tumbler", tumbler_profile), *GLASS), z=0)
    return s3d.assembly("bedside_carafe_tumbler", carafe, water, tumbler)
