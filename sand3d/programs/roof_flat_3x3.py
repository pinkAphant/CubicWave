"""Vice City flat stucco roof: 3000 x 3000 x 300 — 200 slab + 100 parapet lip.

Cream stucco slab with a chamfered rim; the parapet is four 100 mm strips
(each its own part and collider, so the roof stays walkable inside the lip),
two scuppers cut through the front and back strips down to the slab.
"""
import sand3d as s3d

W, T, LIP = 3000, 200, 100
STUCCO = ("concrete", "#d9d0bd")


def build():
    slab = s3d.material(s3d.box("slab", W, W, T), *STUCCO)
    s3d.chamfer(slab, 15, "top side")
    strips = []
    pw = 200
    inner = W - 2 * pw
    for name, args in (("parapet_front", (W, pw, -1400)), ("parapet_back", (W, pw, 1400)),
                       ("parapet_left", (pw, inner, None)), ("parapet_right", (pw, inner, None))):
        if name.endswith(("front", "back")):
            s = s3d.material(s3d.at(s3d.box(name, args[0], args[1], LIP),
                                    y=args[2], z=T), *STUCCO)
        else:
            x = -1400 if name.endswith("left") else 1400
            s = s3d.material(s3d.at(s3d.box(name, args[0], args[1], LIP),
                                    x=x, z=T), *STUCCO)
        s3d.chamfer(s, 10, "top side")
        strips.append(s)
    # scuppers through the front and back strips
    for s, y in ((strips[0], -1400), (strips[1], 1400)):
        s = s3d.cut(s, *[s3d.at(s3d.box("scupper", 120, 240, 110), x=x, y=y, z=T)
                         for x in (-900, 900)])
    return s3d.assembly("roof_flat_3x3", slab, *strips)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/roof_flat_3x3.glb")
