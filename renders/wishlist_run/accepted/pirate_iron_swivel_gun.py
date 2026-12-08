"""Iron Rail Swivel Gun Post 520x780x1180 mm seated at z=0: oak ship-bulwark timber post topped with a steel U-yoke cradling a flared-muzzle brass swivel cannon."""
import sand3d as s3d

OAK = ("oak", "#6B462A")
STEEL = ("steel", "#343840")
BRASS = ("brass", "#C99A3B")


def build():
    parts = []
    with s3d.facets(10):
        # Oak ship-bulwark timber post (z=0..760)
        post = s3d.at(s3d.material(s3d.box("bulwark_post", 220, 220, 760), *OAK), z=0)
        cap = s3d.at(s3d.material(s3d.box("post_cap", 260, 260, 40), *OAK), z=760)
        parts += [post, cap]

        # Steel U-yoke arms (z=800..1000)
        for sx in (-1, 1):
            arm = s3d.at(s3d.material(s3d.box(f"yoke_arm_{sx}", 30, 60, 200), *STEEL),
                         x=sx * 130, z=800)
            parts.append(arm)
        yoke_base = s3d.at(s3d.material(s3d.box("yoke_base", 290, 60, 40), *STEEL), z=800)
        parts.append(yoke_base)

        # Flared-muzzle brass swivel cannon (axis along Y, z=940)
        with s3d.facets(10):
            breech = s3d.at(s3d.material(s3d.sphere("cannon_breech", 150), *BRASS),
                            y=260, z=940)
            barrel = s3d.at(s3d.material(s3d.cone("cannon_barrel", 90, 520, d2=150), *BRASS),
                            y=260, z=940, rx=90)
            muzzle = s3d.at(s3d.material(s3d.tube("cannon_muzzle", 150, 100, 60), *BRASS),
                            y=-260, z=940, rx=90)
            parts += [breech, barrel, muzzle]

    return s3d.assembly("pirate_iron_swivel_gun", *parts)
