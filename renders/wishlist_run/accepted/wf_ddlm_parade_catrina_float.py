"""Wheeled La Catrina parade float with marigold arches and skeleton queen bust."""
import sand3d as s3d

PURPLE = ("painted_metal", "#6E2585")
GOLD = ("painted_metal", "#E8B820")
BONE = ("ceramic", "#F4EFE6")
CRIMSON = ("painted_metal", "#B81D24")
TIRE = ("rubber", "#1E2025")

WIDTH = 2800
DEPTH = 1250
HEIGHT = 2450


def build():
    parts = []
    with s3d.facets(8):
        for i, (wx, wy) in enumerate(((-1050, -480), (1050, -480), (-1050, 480), (1050, 480))):
            wheel = s3d.at(s3d.cylinder("parade_wheel_%d" % i, 420, 120), x=wx, y=wy, z=210, rx=90)
            parts.append(s3d.material(wheel, *TIRE))

    chassis = s3d.at(s3d.box("parade_chassis", WIDTH, DEPTH, 320), z=280)
    parts.append(s3d.material(chassis, *PURPLE))

    # Marigold arches along front and back
    for i, ax in enumerate((-1000, 0, 1000)):
        for j, sy in enumerate((-1, 1)):
            arch = s3d.at(s3d.box("marigold_arch_%d_%d" % (i, j), 140, 140, 680), x=ax, y=sy * 520, z=600)
            parts.append(s3d.material(arch, *GOLD))

    # Giant skeleton queen bust seated at z=600
    bust_base = s3d.at(s3d.box("catrina_bust_base", 1100, 720, 480), z=600)
    parts.append(s3d.material(bust_base, *PURPLE))

    with s3d.facets(8):
        torso = s3d.at(s3d.cone("catrina_torso", 760, 620, d2=420), z=1080)
        parts.append(s3d.material(torso, *BONE))

        skull = s3d.at(s3d.sphere("catrina_skull", 460), z=1700)
        parts.append(s3d.material(skull, *BONE))

        hat_brim = s3d.at(s3d.cylinder("catrina_hat_brim", 780, 40), z=2060)
        hat_crown = s3d.at(s3d.cylinder("catrina_hat_crown", 480, 350), z=2100)
        parts.extend([s3d.material(hat_brim, *CRIMSON), s3d.material(hat_crown, *PURPLE)])

        for i, fx in enumerate((-220, 0, 220)):
            flower = s3d.at(s3d.sphere("hat_marigold_%d" % i, 160), x=fx, y=-220, z=2120)
            parts.append(s3d.material(flower, *GOLD))

    return s3d.assembly("wf_ddlm_parade_catrina_float", *parts)
