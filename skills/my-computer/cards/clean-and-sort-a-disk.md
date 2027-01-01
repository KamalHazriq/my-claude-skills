---
title: Clean and sort a full disk
use_when: The computer or a drive is full or slow, or the user wants photos, clips and folders tidied, sorted by date and event, or moved to another drive
say: Sort my photos by date and free up drive D
get: A numbered list first. Only the numbers you approve get moved
source: own chats on this computer, July to December 2026
author: own notes
added: 2026-12-28
builds_with: disk-cleanup
---

Measure, show a numbered list, and touch only the numbers the user says yes to. On the user's laptop this took C: from 74 GB free to 171 GB free, with nothing lost.

## Recipe

1. Measure first. List the biggest folders and what each one is for, before suggesting anything.
2. Show numbered rows: what it is, how big, what happens if it goes, and your advice. The user answers like "do 1 2 4, keep 3".
3. Do only those numbers. Finished projects are usually moved to the other drive, not deleted.
4. To move: copy, compare the number of files and the total size, then remove the original.
5. To sort photos: read the date inside each photo, not the file's date. Use one folder per event, such as `2024\2024-05-02 Beach trip`, and one `Misc` folder per month for the rest.
6. Save an undo list, a CSV with the old and new place of every file.
7. Measure again and report free space before and after.

## Values

| What | Usually safe to clear | From |
|---|---|---|
| App caches | npm, pip, uv, graphics card shaders | own project |
| Finished video work | frames and old previews, once the final film is posted and copied | own project |
| Installers | setup files of apps that are already installed | own project |
| Copies | only files that match exactly, never just the same name | own project |

## Watch out

- Screenshots and personal photos are the user's to choose. A "probably not needed" clean-up of 612 screenshots had to be undone.
- Leave a project alone while they are still editing it. Ask first.
- Some tools store one file under several names (hard links), so deleting a "copy" frees nothing.
- A camera with a wrong clock gives wrong dates. Put those in a folder to check by hand.
- For code folders, make sure everything is pushed to GitHub before removing them.
