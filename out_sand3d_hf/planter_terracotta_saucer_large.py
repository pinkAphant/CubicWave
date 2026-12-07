"""planter_terracotta_saucer_large — flared terracotta pot on drip saucer.

360x360x340mm, floor z=0. 14-facet drip saucer (d=340 h=45, ceramic
#B55A3B) cradling a tapered thick-walled hollow pot (d_bot=240 d_top=360
h=320, rolled lip, cavity d=300 x 260 deep, half-filled with soil #3E2B1E).
"""
import sand3d as s3d

W, D, H = 360, 360, 340
TERRA = ("ceramic", "#B55A3B")
SOIL = ("soil", "#3E2B1E")

SAUCER_H = 45
POT_Z0 = 10
POT_H = 330

# revolved wall profile: outer bottom -> outer top -> rolled lip -> inner top
# -> inner wall -> cavity floor (70 above pot base)
PROFILE = [(120, 0), (178, POT_H - 50), (180, POT_H - 30), (180, POT_H),
           (162, 330), (150, 70)]


def build():
    with s3d.facets(12):
        saucer = s3d.material(
            s3d.at(s3d.shell(s3d.cylinder("drip_saucer", 340, SAUCER_H), 14,
                             open="+Z"), z=0), *TERRA)
    with s3d.facets(12):
        pot = s3d.material(
            s3d.at(s3d.revolve("terracotta_pot", s3d.poly(PROFILE)),
                   z=POT_Z0), *TERRA)
        soil = s3d.material(
            s3d.at(s3d.cylinder("soil_fill", 304, 135),
                   z=POT_Z0 + 60), *SOIL)

    return s3d.assembly("planter_terracotta_saucer_large", saucer, pot, soil)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/planter_terracotta_saucer_large.glb")
