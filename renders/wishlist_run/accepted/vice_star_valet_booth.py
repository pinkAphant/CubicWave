"""Vice City C12 star_island valet booth seated at z=0: terracotta and ivory stucco octagonal valet kiosk with wrap-around glass and overhanging roof."""
import sand3d as s3d

STUCCO = ("concrete", "#F0E9DC")
TERRA = ("concrete", "#C96A4B")
GLASS = ("glass", "#9FD8E8")
NEON = ("light", "#FF4FA3")
STEEL = ("brushed_steel", "#C4CCD2")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("stucco_plinth", 1200, 220), *STUCCO))
        parts.append(s3d.at(s3d.material(s3d.cylinder("terra_band", 1160, 120), *TERRA), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_wrap", 1080, 1260), *GLASS), z=340))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mullion_ring", 1120, 80), *TERRA), z=960))
        parts.append(s3d.at(s3d.material(s3d.cylinder("roof_cornice", 1200, 120), *STUCCO), z=1600))
        parts.append(s3d.at(s3d.material(s3d.cylinder("roof_cap", 1100, 100), *TERRA), z=1720))
        parts.append(s3d.at(s3d.material(s3d.cylinder("roof_finial", 160, 380), *STEEL), z=1820))
    parts.append(s3d.at(s3d.material(s3d.box("neon_pink_band", 1140, 1140, 60), *NEON), z=1560))
    return s3d.assembly("vice_star_valet_booth", *parts)
