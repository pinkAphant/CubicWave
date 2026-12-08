"""Classic corded-style personal wand massager standing on a dock ring."""
import sand3d as s3d

DOCK = ("plastic", "#E6E8EC")
HANDLE = ("glossy_plastic", "#F4F5F8")
NECK = ("rubber", "#B8BDC4")
HEAD = ("foam", "#F0F2F5")


def build():
    parts = []
    with s3d.facets(12):
        # Dock ring seated flush at z=0
        dock_ring = s3d.at(
            s3d.material(s3d.tube("wand_dock_ring", 64, 44, 16), *DOCK),
            z=0,
        )
        parts.append(dock_ring)

        # Tapered handle barrel (z=16..210)
        handle = s3d.at(
            s3d.material(s3d.cone("wand_handle_barrel", 44, 194, d2=34), *HANDLE),
            z=16,
        )
        parts.append(handle)

        # Flexible accordion neck (z=210..251)
        neck = s3d.at(
            s3d.material(s3d.cylinder("wand_flexible_neck", 26, 41), *NECK),
            z=210,
        )
        parts.append(neck)

        # 64 mm spherical foam head (z=251..315)
        head = s3d.at(
            s3d.material(s3d.sphere("wand_foam_head", 64), *HEAD),
            z=251,
        )
        parts.append(head)

    return s3d.assembly("massager_wand_classic", *parts)
