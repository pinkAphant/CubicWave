"""Rust C12 rustbelt skin sam site seated at z=0: flaking oxide (#8b3a2b) and galvanized steel (#9aa2a8) surface-to-air missile launcher with rotating pod, four launch tubes, and radar dish. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OXIDE = ('painted_metal', '#8B3A2B')
GALV = ('brushed_steel', '#9AA2A8')
DARK = ('steel', '#34383C')
TUBE = ('painted_metal', '#5A3A30')
DISH = ('painted_metal', '#B8BCC0')

BASE_W = 1200
BASE_D = 1200
BASE_H = 120


def build():
    parts = []
    # octagonal base pad seated at z=0
    with s3d.facets(8):
        pad = s3d.at(s3d.material(s3d.cylinder('base_pad', BASE_W, BASE_H), *OXIDE), z=0)
        parts.append(pad)

    # central pedestal column
    with s3d.facets(8):
        pedestal = s3d.at(s3d.material(s3d.cylinder('pedestal', 320, 420), *DARK), z=BASE_H)
        parts.append(pedestal)

    # rotating launcher pod with four launch tubes
    pod_z = BASE_H + 420
    with s3d.facets(8):
        pod = s3d.at(s3d.material(s3d.cylinder('launcher_pod', 520, 420), *OXIDE), z=pod_z)
        parts.append(pod)
        for i, (tx, ty) in enumerate(((-180, -180), (180, -180), (-180, 180), (180, 180))):
            tube = s3d.at(s3d.material(s3d.cylinder(f'launch_tube_{i}', 160, 620), *TUBE), x=tx, y=ty, z=pod_z + 40)
            parts.append(tube)

    # rear radar mast + dish
    with s3d.facets(8):
        mast = s3d.at(s3d.material(s3d.box('radar_mast', 120, 120, 1110), *GALV), x=0, y=420, z=BASE_H)
        parts.append(mast)
        dish = s3d.at(s3d.material(s3d.cylinder('radar_dish', 420, 60), *DISH), x=0, y=420, z=BASE_H + 1110)
        parts.append(dish)

    return s3d.assembly('c12_rustbelt_sam_site', *parts)
