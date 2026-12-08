"""laundry_hamper_foldable — 360x360x560 mm collapsible round woven fabric laundry hamper."""
import sand3d as s3d

FABRIC = ("fabric", "#D8D0C2")
LEATHER = ("leather", "#6E4428")
PLASTIC = ("plastic", "#2C3038")


def build():
    parts = []
    with s3d.facets(20):
        # woven fabric body: open basket with a real cavity
        body = s3d.cylinder("hamper_body", 340, 520)
        body = s3d.at(body, z=0)
        body = s3d.shell(body, 12, open="+Z")
        parts.append(s3d.material(body, *FABRIC))
        # dark plastic rim ring seated on the body top
        rim = s3d.tube("rim_ring", 360, 320, 40)
        rim = s3d.at(rim, z=520)
        parts.append(s3d.material(rim, *PLASTIC))
        # leather side carry handles
        for sx in (-1, 1):
            handle = s3d.box(f"carry_handle_{'l' if sx < 0 else 'r'}", 20, 120, 30)
            handle = s3d.at(handle, x=sx * 170, z=400)
            parts.append(s3d.material(handle, *LEATHER))
    return s3d.assembly("laundry_hamper_foldable", *parts)
