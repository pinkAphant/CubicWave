"""Waterproof `brass` (#c29a3e) pocket match-safe cylinder seated at z=0 with knurled screw cap and bottom strike plate."""
import sand3d as s3d

BRASS = ("brass", "#C29A3E")
STEEL = ("brushed_steel", "#AEB6BE")


def build():
    with s3d.facets(12):
        strike = s3d.at(s3d.material(s3d.cylinder("strike_plate", 28, 10), *STEEL), z=0)
        body = s3d.at(s3d.material(s3d.cylinder("safe_body", 26, 52), *BRASS), z=10)
        cap = s3d.at(s3d.material(s3d.cylinder("knurled_cap", 28, 16), *BRASS), z=62)
    return s3d.assembly("match_safe_brass_cyl", strike, body, cap)
