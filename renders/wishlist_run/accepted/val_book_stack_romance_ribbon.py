"""Three graduated vintage love-sonnet books tied with a ribbon and rosebud."""
import sand3d as s3d

RED = ("velvet", "#b82525")
PINK = ("velvet", "#f472b6")
CREAM = ("velvet", "#faf7f2")
GOLD = ("velvet", "#d4a843")


def build():
    parts = []
    # Bottom book: 230 x 165 x 38 at z=0
    parts.append(s3d.at(s3d.material(s3d.box("book_red_cover", 230, 165, 10), *RED), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("book_red_pages", 216, 151, 18), *CREAM), x=6, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("book_red_cover_top", 230, 165, 10), *RED), z=28))

    # Middle book: 214 x 152 x 36 at z=38
    parts.append(s3d.at(s3d.material(s3d.box("book_pink_cover", 214, 152, 10), *PINK), z=38))
    parts.append(s3d.at(s3d.material(s3d.box("book_pink_pages", 200, 138, 16), *CREAM), x=6, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("book_pink_cover_top", 214, 152, 10), *PINK), z=64))

    # Top book: 198 x 140 x 34 at z=74
    parts.append(s3d.at(s3d.material(s3d.box("book_cream_cover", 198, 140, 10), *CREAM), z=74))
    parts.append(s3d.at(s3d.material(s3d.box("book_cream_pages", 184, 126, 14), *CREAM), x=6, z=84))
    parts.append(s3d.at(s3d.material(s3d.box("book_cream_cover_top", 198, 140, 10), *CREAM), z=98))

    # Gold ribbon wrapping the stack
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_front", 22, 168, 115), *GOLD), x=-45, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_back", 22, 168, 115), *GOLD), x=-45, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ribbon_top", 22, 140, 12), *GOLD), x=-45, z=103))

    # Rosebud on top
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("rosebud", 26), *RED), x=35, y=15, z=108))

    return s3d.assembly("val_book_stack_romance_ribbon", *parts)
