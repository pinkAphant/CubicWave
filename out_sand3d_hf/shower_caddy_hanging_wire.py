"""Over-showerhead chrome wire hanging caddy 280x130x560mm."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DD")


def build():
    parts = []
    with s3d.facets(6):
        # curved neck hook collar over the showerhead pipe
        collar_pts = [(32, 0, 554), (22, 22, 554), (0, 32, 554), (-22, 22, 554),
                      (-32, 0, 554), (-22, -22, 554), (0, -32, 554), (22, -22, 554),
                      (32, 0, 554)]
        parts.append(s3d.material(s3d.wire("neck_hook_collar", collar_pts, 12), *CHROME))

        def basket(tag, floor_z, rim_z, long_posts, back_posts):
            fl = s3d.at(s3d.material(
                s3d.box(f"{tag}_floor", 268, 130, 10), *CHROME), z=floor_z)
            loop = s3d.wire(f"{tag}_rim", [
                (-134, -59, rim_z), (134, -59, rim_z),
                (134, 59, rim_z), (-134, 59, rim_z),
                (-134, -59, rim_z)], 12)
            s3d.material(loop, *CHROME)
            ps = [fl, loop]
            for sx in (-134, 134):
                for sy in (-59,) if not back_posts else (-59, 59):
                    z0, z1 = long_posts
                    p = s3d.wire(f"{tag}_post_{sx}_{sy}",
                                 [(sx, sy, z0), (sx, sy, z1)], 12)
                    ps.append(s3d.material(p, *CHROME))
            return ps

        # lower basket: soap tray slab hangs directly under its floor
        parts += basket("basket_low", 40, 115, (50, 115), False)
        tray = s3d.at(s3d.material(s3d.box("soap_tray", 200, 122, 45), *CHROME), z=0)
        parts.append(tray)
        # upper basket: front posts reach down to the lower rim, back posts to the hook
        parts += basket("basket_top", 240, 310, (115, 310), True)
        for sx in (-134, 134):
            parts.append(s3d.material(s3d.wire(
                f"neck_post_{sx}", [(sx, 59, 310), (sx, 59, 496)], 12), *CHROME))
            parts.append(s3d.material(s3d.wire(
                f"neck_wire_{sx}", [(sx, 59, 484), (28 * (1 if sx > 0 else -1), 0, 554)], 12), *CHROME))

        # twin washcloth hooks under the lower basket front rim
        for i, sx in enumerate((-90, 90)):
            parts.append(s3d.material(s3d.wire(
                f"cloth_hook_{i}", [(sx, -59, 112), (sx - 12, -47, 70)], 12), *CHROME))

    return s3d.assembly("shower_caddy_hanging_wire", *parts)
