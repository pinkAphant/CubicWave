"""Heavywind brushed-steel patio ashtray with funnel lid and extinguisher post."""
import sand3d as s3d

STEEL = ("brushed_steel", "#788088")
CHROME = ("chrome", "#C0C8D0")


def build():
    with s3d.facets(12):
        base = s3d.at(s3d.cylinder("ashtray_base", 128, 22), z=0)
        funnel = s3d.at(s3d.cone("funnel_lid", 128, 42, d2=48), z=22)
        post = s3d.at(s3d.cylinder("extinguisher_post", 16, 28), z=40)
        cap = s3d.at(s3d.dome("post_cap", 22, 10), z=64)
    return s3d.assembly("ashtray_patio_steel", s3d.material(base, *STEEL), s3d.material(funnel, *STEEL), s3d.material(post, *CHROME), s3d.material(cap, *CHROME))
