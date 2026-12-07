"""Commercial countertop espresso burr grinder with smoked glass bean hopper."""
import sand3d as s3d

DARK_METAL = ("painted_metal", "#262A30")
STEEL = ("brushed_steel", "#C4CCD2")
SMOKED_GLASS = ("glass", "#706050")
BEANS = ("walnut", "#3B2416")
CAP_BLK = ("plastic", "#1B1E22")


def build():
    parts = []
    # Base drip tray at z=4..28 (overlapping motor_tower at y=-70)
    parts.append(s3d.at(s3d.material(s3d.box("drip_tray", 220, 120, 24), *STEEL), y=-110, z=4))

    # Motor tower (180 x 240 x 320 at y=50, z=0..320 -> y=-70..170)
    parts.append(s3d.at(s3d.material(s3d.box("motor_tower", 180, 240, 320), *DARK_METAL), y=50, z=0))

    # Front brushed_steel doser chamber cylinder (d=110, h=140, y=-115) & portafilter fork
    with s3d.facets(12):
        doser = s3d.material(s3d.cylinder("doser_chamber", 110, 140), *STEEL)
        parts.append(s3d.at(doser, y=-115, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("portafilter_fork", 90, 90, 16), *STEEL), y=-110, z=84))

    # Flared smoked glass conical bean hopper (z=320..560) + bean mass + black top cap (z=560..580)
    with s3d.facets(12):
        hopper = s3d.material(s3d.cone("bean_hopper", 96, 224, d2=216), *SMOKED_GLASS)
        beans = s3d.material(s3d.cylinder("bean_mass", 196, 24), *BEANS)
        cap = s3d.material(s3d.cylinder("hopper_cap", 220, 20), *CAP_BLK)
        parts.append(s3d.at(hopper, y=50, z=320))
        parts.append(s3d.at(beans, y=50, z=540))
        parts.append(s3d.at(cap, y=50, z=560))

    return s3d.assembly("diner_coffee_grinder_hopper", *parts)
