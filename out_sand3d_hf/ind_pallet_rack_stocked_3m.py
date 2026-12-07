"""ind_pallet_rack_stocked_3m — 3000x1120x3600 mm 3-tier stocked industrial pallet rack bay."""
import sand3d as s3d

BLUE = ("painted_metal", "#1F5E78")
ORANGE = ("painted_metal", "#E65A1C")
PINE = ("pine", "#C69B64")
CARDBOARD = ("plastic", "#B98A52")
DSTEEL = ("painted_metal", "#5A6168")
WRAP = ("glossy_plastic", "#DCE3E8")


def build():
    parts = []
    # upright end frames: posts + truss braces
    for sx, tag in ((-1, "l"), (1, "r")):
        for sy, t2 in ((-1, "f"), (1, "b")):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"upright_{tag}_{t2}", 120, 120, 3600), x=sx * 1440, y=sy * 500, z=0), *BLUE))
        parts.append(s3d.material(
            s3d.wire(f"truss_diag_{tag}", [(sx * 1440, -440, 300), (sx * 1440, 440, 1700)], 50), *BLUE))

    # 3 tiers of orange cross beams
    tiers = (0, 1160, 2310)
    for i, zc in enumerate(tiers):
        for sy, t2 in ((-1, "f"), (1, "b")):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"beam_{i}_{t2}", 2760, 140, 140), y=sy * 470, z=zc), *ORANGE))

    # 2 stocked pallets per tier
    for i, zc in enumerate(tiers):
        for px, ptag in ((-720, "l"), (720, "r")):
            # pallet blocks + deck slats
            for bx in (-380, 0, 380):
                parts.append(s3d.material(
                    s3d.at(s3d.box(f"pallet_{i}_{ptag}_block_{bx}", 120, 840, 130), x=px + bx, z=zc + 140), *PINE))
            for s in range(5):
                parts.append(s3d.material(
                    s3d.at(s3d.box(f"pallet_{i}_{ptag}_slat_{s}", 1000, 100, 40), x=px, y=-320 + s * 160, z=zc + 270), *PINE))
            load_z = zc + 310
            kind = (i * 2 + (0 if ptag == "l" else 1)) % 3
            if kind == 0:
                # strapped carton stack
                for c in range(4):
                    cx = px - 250 + (c % 2) * 500
                    cy = -190 + (c // 2) * 380
                    parts.append(s3d.material(
                        s3d.at(s3d.box(f"carton_{i}_{ptag}_{c}", 460, 340, 400), x=cx, y=cy, z=load_z), *CARDBOARD))
                parts.append(s3d.material(
                    s3d.at(s3d.box(f"strap_{i}_{ptag}", 1020, 740, 36), x=px, y=0, z=load_z + 180), *DSTEEL))
            elif kind == 1:
                # shrink-wrapped freight cube
                parts.append(s3d.material(
                    s3d.at(s3d.box(f"wrapcube_{i}_{ptag}", 900, 780, 680), x=px, y=0, z=load_z), *WRAP))
            else:
                # ribbed steel drums
                for d in range(2):
                    dx = px - 270 + d * 540
                    dz = load_z + d * 8
                    with s3d.facets(12):
                        parts.append(s3d.material(
                            s3d.at(s3d.cylinder(f"drum_{i}_{ptag}_{d}", 560, 680), x=dx, y=0, z=dz), *DSTEEL))
                    for rz in (180, 480):
                        with s3d.facets(8):
                            parts.append(s3d.material(
                                s3d.at(s3d.torus(f"drum_rib_{i}_{ptag}_{d}_{rz}", 590, 24), x=dx, y=0, z=dz + rz - 24), *DSTEEL))
    return s3d.assembly("ind_pallet_rack_stocked_3m", *parts)
