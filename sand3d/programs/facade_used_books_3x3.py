"""facade_used_books_3x3 — 3000 x 400 x 3000 Used Books storefront with colorful book rows."""
import sand3d as s3d

W, D, H = 3000, 200, 3000
STONE = ("concrete", "#7b8086")
FRAME = ("painted_metal", "#2b3038")
SIGN_BG = ("plastic", "#f1ece0")
SIGN_FG = ("plastic", "#1e293b")
GLASS = ("glass", "#93c5fd")
SHELF = ("oak", "#7c4a21")
BOOK_COLORS = ("#dc2626", "#2563eb", "#16a34a", "#d97706", "#9333ea")

PIECE_META = {
    "no_collider": ["sign_text", "bk_0_0_0", "bk_1_0_0", "bk_2_0_0", "bk_3_0_0", "bk_4_0_0"],
}


def build():
    pier_l = s3d.at(s3d.box("pier_l", 320, D, H), x=-1340, y=0, z=0)
    pier_r = s3d.at(s3d.box("pier_r", 320, D, H), x=1340, y=0, z=0)
    apron = s3d.at(s3d.box("apron", 2360, D - 20, 420), x=0, y=10, z=0)
    over = s3d.at(s3d.box("over_wall", 2360, D, 780), x=0, y=0, z=2220)
    stone = s3d.material(s3d.join(pier_l, pier_r, apron, over), *STONE)

    sill = s3d.at(s3d.box("window_sill", 2400, 220, 70), x=0, y=-10, z=420)
    cornice = s3d.at(s3d.box("cornice", W, 240, 90), x=0, y=-20, z=2910)
    frame = s3d.material(s3d.join(sill, cornice), *FRAME)

    # 3 interior bookshelves + colorful low-poly book rows behind display glass
    shelves = [s3d.at(s3d.box(f"shelf_{s}", 2280, 120, 40), x=0, y=40, z=560 + s * 460) for s in range(3)]
    shelf_wood = s3d.material(s3d.join(shelves[0], *shelves[1:]), *SHELF)

    book_groups = []
    for c_idx, col in enumerate(BOOK_COLORS):
        blocks = []
        for row in range(3):
            for k in range(3):
                bx = -980 + ((row * 3 + k) * 5 + c_idx) * 105 % 1960
                bh = 220 + ((c_idx + row + k) % 3) * 45
                blocks.append(s3d.at(s3d.box(f"bk_{c_idx}_{row}_{k}", 75, 90, bh), x=bx, y=40, z=600 + row * 460))
        book_groups.append(s3d.material(s3d.join(blocks[0], *blocks[1:]), "plastic", color=col))

    glass = s3d.material(s3d.at(s3d.box("display_glass", 2340, 20, 1730), x=0, y=-60, z=490), *GLASS)
    sign_box = s3d.material(s3d.at(s3d.box("sign_box", 2160, 80, 420), x=0, y=-140, z=2360), *SIGN_BG)
    letters = s3d.extrude("sign_text", s3d.text("USED BOOKS", 220), 20)
    letters = s3d.at(letters, rx=90)
    letters = s3d.material(s3d.at(letters, x=0, y=-180, z=2430, anchor="-Y-Z"), *SIGN_FG)

    return s3d.assembly("facade_used_books_3x3", stone, frame, shelf_wood, *book_groups, glass, sign_box, letters)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/facade_used_books_3x3.glb")
