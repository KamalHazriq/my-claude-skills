# Design of the gallery page

Read this before changing `assets/gallery.html`. First made with the skill `frontend-god-mode` on 28 December 2026. Filters and a demo for every skill were added on 1 January 2027.

**Who and what:** the user, on a laptop or phone, wants to find a skill, see it work, and copy the words that start it. The bookcase comes first, and the picked book plays right beside it.

- **The one special thing:** a bookcase with a book for every skill. Each shelf is a job, and its name sits on the edge of the board, like in a library.
- **Two filters.** Job: edit a video, video from code, website, 3D, app, Claude, PC. Which skills: In use, New, For later, All. The page opens on In use. Picking a job shows everything in that job, so the user never lands on a nearly empty shelf.
- **In use** is every saved card, both whole skills, and the other skills with `used` in `others.json`. **New** is what was saved on the latest day. **For later** is installed and not used yet. Nothing is switched off.
- **The address keeps the filter,** such as `#3d`, `#film` or `#video/later`, so you can send the user straight to a shelf.
- **Every skill shows two lines:** "Say this" (real words to paste) and "You get" (the result). The copied text starts with the skill's name, so Claude picks the right one.
- **Order:** search, filters, bookcase, picked skill (demo, two lines, Copy this, Read the recipe or See it big), then all of them as moving tiles.
- **Boards:** big shelves first, small ones share a board. A shelf that is too long is split evenly. One shelf alone gets taller books. This is worked out in `shelf()`.
- **Below 1000 px:** the picked skill goes under the bookcase. **Below 700 px:** the bookcase is one strip to swipe, and the tiles are two to a row.
- **Type:** Archivo, built into the page, narrow on the books. Nothing loads from the internet.
- **Colour:** green-grey neutrals, light and dark. Strong colour belongs to the books only. Job colours are in `INKS`; a new job takes one from `MORE`.
- **Motion:** the books rise once when the page opens, and the picked one stands higher. All of it stops with reduced motion, and demos show their end picture.
- **3D:** a browser allows few live 3D scenes at once. Tiles show a still picture, and only the ones nearest the middle of the screen run: 8 with a mouse, 2 on a phone. See it big lets the user drag the scene.
- **Keys:** `/` goes to search, left and right arrows walk along the books, Esc closes the window.
- **Must keep working:** `__FONT__`, `__JOBS__`, `__ALL__` and `__LIBS__`, demos in sandboxed frames, search, both filters, copy, titles never cut off on a book, no sideways scrolling at 320 px, one file that opens without internet (about 2 MB).
