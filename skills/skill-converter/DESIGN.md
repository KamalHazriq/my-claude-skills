# Design of the gallery page

Read this before changing `assets/gallery.html`. Made with the skill `frontend-god-mode` on 28 December 2026.

**Who and what:** the user, on a laptop or phone, wants to find a saved technique, see it move, and copy the prompt for it. The bookcase comes first, and the picked book plays right beside it.

- **The one special thing:** a bookcase with a book for every card. Shelf names sit on the edge of the boards, like in a library. Clicking a name filters.
- **Order:** search, bookcase, picked card (demo, when to use it, Copy prompt, Read the recipe), then all cards as moving tiles, then every other installed skill as a plain list.
- **Boards:** big shelves first, small ones share a board. A shelf that is too long is split evenly. This is worked out in `shelf()`.
- **Below 1000 px:** the picked card goes under the bookcase. **Below 700 px:** the bookcase is one strip to swipe.
- **Type:** Archivo, built into the page, narrow on the books. Nothing loads from the internet.
- **Colour:** green-grey neutrals, light and dark. Strong colour belongs to the books only. Shelf colours are in `INKS`; a new shelf takes one from `MORE`.
- **Motion:** the books rise once when the page opens, and the picked one stands higher. All of it stops with reduced motion.
- **Keys:** `/` goes to search, left and right arrows walk along the books, Esc closes the recipe.
- **The plain list** comes from `assets/others.json`: one short line per skill, in plain words. It has no colour or motion, so the books stay the main thing.
- **Must keep working:** `__FONT__`, `__LABELS__`, `__CARDS__` and `__OTHERS__`, demos in sandboxed frames, search, filter, copy, titles never cut off on a book, no sideways scrolling at 320 px.
