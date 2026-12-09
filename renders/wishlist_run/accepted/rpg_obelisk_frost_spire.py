"""Frostbound Ice Obelisk: snow drift mound, jagged translucent ice shard, glowing rune collar."""
import sand3d as s3d

SNOW = ("snow", "#E8F2F8")
ICE = ("glass", "#98D8F8")
RUNE = ("light", "#B8F0FF")


def build():
    with s3d.facets(6):
        drift = s3d.cone("snow_drift_mound", 920, 220, d2=520)
        drift = s3d.at(drift, z=0)
        drift = s3d.material(drift, *SNOW)

        spire = s3d.cone("ice_shard_pillar", 420, 2050, d2=60)
        spire = s3d.at(spire, z=220)
        spire = s3d.material(spire, *ICE)

        rune_collar = s3d.extrude("frost_rune_collar", s3d.polygon(6, 480), 120)
        rune_collar = s3d.at(rune_collar, z=1180)
        rune_collar = s3d.material(rune_collar, *RUNE)

        crown = s3d.at(s3d.cone("frost_crown_spike", 180, 180, d2=0), z=2270)
        crown = s3d.material(crown, *ICE)

    return s3d.assembly("rpg_obelisk_frost_spire", drift, spire, rune_collar, crown)
