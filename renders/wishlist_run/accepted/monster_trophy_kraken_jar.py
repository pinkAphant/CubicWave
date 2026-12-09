"""monster_trophy_kraken_jar — Kraken Tentacle Specimen Jar (560x560x1180 mm).

Octagonal walnut stand (z=0..120) with brass collar rings holding a giant sealed
glass cylinder (z=120..1080) with a coiled crimson tentacle inside and a brass
crown lid (z=1080..1180).
"""
import sand3d as s3d

WALNUT = ("walnut", "#523420")
GLASS = ("glass", "#bce8e0")
CRIMSON = ("painted_metal", "#8c3858")
BRASS = ("brass", "#c9a24a")


def build():
    with s3d.facets(8):
        stand = s3d.at(s3d.material(s3d.cylinder("oct_stand", 560, 120), *WALNUT), z=0)
        collar_lo = s3d.at(s3d.material(s3d.cylinder("collar_lo", 480, 40), *BRASS), z=120)
        jar = s3d.at(s3d.material(s3d.cylinder("glass_jar", 440, 920), *GLASS), z=160)
        lid = s3d.at(s3d.material(s3d.cylinder("crown_lid", 480, 60), *BRASS), z=1080)
        finial = s3d.at(s3d.material(s3d.sphere("lid_finial", 80), *BRASS), z=1100)

    with s3d.facets(6):
        coil = s3d.at(s3d.material(s3d.torus("tentacle_coil", 260, 90), *CRIMSON), z=200)
        curl = s3d.at(s3d.material(s3d.torus("tentacle_curl", 150, 70), *CRIMSON), z=420)
        tip = s3d.at(s3d.material(s3d.cone("tentacle_tip", 110, 300, d2=20), *CRIMSON), z=560)

    return s3d.assembly(
        "monster_trophy_kraken_jar",
        stand, collar_lo, jar, lid, finial, coil, curl, tip,
    )
