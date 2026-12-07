"""Industrial steel-and-walnut counter stool 420x420x660mm, floor z=0."""
import sand3d as s3d

METAL = ("painted_metal", "#30353B")
WALNUT = ("walnut", "#5D3C23")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def build():
    p = []
    with s3d.facets(6):
        # four splayed tubular steel legs (wire tubes, flared feet at bbox corners)
        for sx, tx in ((-1, "l"), (1, "r")):
            for sy, ty in ((-1, "f"), (1, "b")):
                leg = s3d.wire(f"angle_leg_{tx}{ty}", [
                    (sx * 190, sy * 193, 2.9), (sx * 120, sy * 120, 630)], 40)
                p.append(s3d.material(leg, *METAL))
        # square welded footrest ring at z=240 threading the legs
        c = 165
        ring = s3d.wire("footrest_ring", [
            (-c, -c, 240), (c, -c, 240), (c, c, 240),
            (-c, c, 240), (-c, -c, 240)], 20)
        p.append(s3d.material(ring, *METAL))
    with s3d.facets(8):
        # rounded-square chamfered walnut seat with hand-carry slot
        seat = s3d.extrude("walnut_seat", s3d.rect(360, 360, r=50), 36)
    seat = s3d.at(s3d.material(seat, *WALNUT), z=624)
    s3d.chamfer(seat, 8, edges="all")
    slot = s3d.at(s3d.extrude("carry_slot_tool", s3d.slot(150, 42), 40), z=622)
    seat = s3d.cut(seat, slot)
    p.append(seat)
    return s3d.assembly("kitchen_bar_stool_industrial_steel", *p)
