"""Heavywind brushed-steel patio ashtray with funnel lid and extinguisher post."""
import sand3d as s3d

STEEL = ("brushed_steel", "#788088")
CHROME = ("chrome", "#C0C8D0")


def build():
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("ashtray_base", 128, 24), *STEEL), z=0)
        funnel = s3d.at(s3d.material(s3d.cone("funnel_lid", 128, 40, d2=48), *STEEL), z=24)
        post = s3d.at(s3d.material(s3d.cylinder("extinguisher_post", 16, 40), *CHROME), z=24)
    return s3d.assembly("ashtray_patio_steel", base, funnel, post)
