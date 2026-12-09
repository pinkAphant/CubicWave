"""Shepherd-hook iron stand with a turned oak acorn birdhouse and bark cap."""
import sand3d as s3d

STEEL = ("steel", "#2E343A")
OAK = ("oak", "#9E6E3E")
BARK = ("bark", "#5A3B24")

WIDTH = 420
DEPTH = 420
HEIGHT = 1580


def build():
    parts = []
    with s3d.facets(10):
        base = s3d.at(s3d.cylinder("weighted_iron_stand_base", 220, 24), x=100, z=0)
        pole = s3d.at(s3d.cylinder("curved_iron_hook_stand_pole", 28, 1436), x=100, z=24)
        hook = s3d.wire("curved_shepherd_iron_hook", [(100, 0, 1460), (100, 0, 1550), (60, 0, 1580), (0, 0, 1550), (0, 0, 1490)], 20)
        parts.extend([s3d.material(base, *STEEL), s3d.material(pole, *STEEL), s3d.material(hook, *STEEL)])
        chain = s3d.wire("hanging_chain", [(0, 0, 1490), (0, 0, 1320)], 12)
        parts.append(s3d.material(chain, *STEEL))
        cup = s3d.at(s3d.cone("turned_oak_acorn_cup", 150, 120, d2=280), z=1080)
        body = s3d.at(s3d.cylinder("turned_oak_acorn_body", 280, 180), z=1200)
        roof = s3d.at(s3d.cone("bark_shingled_acorn_cap", 320, 120, d2=40), z=1380)
        parts.extend([s3d.material(cup, *OAK), s3d.material(body, *OAK), s3d.material(roof, *BARK)])
    entrance = s3d.at(s3d.cylinder("round_bird_entrance", 70, 30), y=-130, z=1290, rx=90)
    parts.append(s3d.material(entrance, *BARK))
    return s3d.assembly("sd_birdhouse_arbor_acorn_hanging_stand", *parts)
