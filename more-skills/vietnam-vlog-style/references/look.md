# The look in numbers
Measured from the finished film (version 12, final 4K). Sizes are for a 720x1280 page; 4K is the same page at 3x.

## Colours
| Use | Colour |
|---|---|
| Titles | `#FFD60A`, 3 px edge `#14161b`, soft shadow below |
| Subtitles | `#FFD53C`, 2 px edge |
| Small text, captions, dates under titles | white, same dark edge |
| Date on the ending | `#FFD60A`, no edge, soft shadow |
| Loading bar | `#FFC531` |
| Card colours, in order | red `#C8102E`, blue `#1C5BD8`, purple `#6B2BC4`, green `#0E8C62`, orange `#E0701A`, pink `#C2187E`, each fading to near black |

## Text
One font: **Be Vietnam Pro**. Only the cards use others: Montserrat 900 ("a new player has appeared!"), Permanent Marker (name), Pixelify Sans (strength, weakness).

| What | Size and weight | Place | How it moves |
|---|---|---|---|
| Main title | 160, 900, two lines | middle, from 392 down | letters rise out of a hidden line, 0.035 s apart |
| Line under it | 40, 700, white | 736 | fades in |
| Day title | 128, 900 | top 150, centred | letters rise; gone after 3.4 s |
| Its date | 42, 700, white | 296 | fades in |
| Place, centred | 88 to 112, 800 | top 120 to 150 | letters rise |
| Place, corner | 72 to 80, 900 | left 44, top 108 | letters rise; gone after 4 s |
| Its date | 33, 700, white | below | fades in |
| Label ("1. black coffee") | 62, 900 | left 44, top 112 | fades in once, stays over clips with the same label |
| Turn counter | name 88, "2/6" 44 white | left 40, top 104 | pops |
| Joke word ("skill issue", "bonk") | 112, 800 | 560 | pops |
| Subtitle and caption | 35, 700 | 250 from the bottom, side margin 56 | subtitle appears at once; caption fades 0.18 s |

"Pops" means it grows with a small overshoot in 0.2 s. A soft dark fade sits under subtitles and captions.

## Shots and rhythm
- 158 shots in 606 s: average 3.8 s, half under 3.3 s, most between 1.9 and 6 s, longest talking clip about 12 s. 18 captions and 33 subtitle lines in the whole film.
- Section lengths: intro 17 s, characters 40, airport 15, sights 55, beach 34, day 2 trip up 27, ride 35, game 49, fog and bridge 66, class 73, boats 63, night boats 44, shopping 43, goodbye and ending 45.
- Cuts move to the nearest beat if it is within 0.42 s, but never cut off speech. Big moments sit on the song's drop. When one song runs a whole section, make lengths whole or half beats (0.46875 s at 128 BPM).
- Whip cut: 0.17 s each side, sideways blur up to 46. Zoom cut: same length, up to 1.9x with blur. Use before a new place or a ride.
- Normal speed for 143 of 158 clips. Slow motion 0.5 to 0.85 for a few nice moments, 5 to 9 times faster for long processes.
- Tall photos drift from 1.00 to 1.06. Wide ones don't move at all.
- Freeze for a joke: last frame held 2.4 s, 1.2x closer, black and white.

## Wide clips and photos
Whole picture across the screen (405 to 480 high) for photos. Clips may be 600 to 900 high when nobody gets cut off, placed left or right with `vx`. Behind it: the same picture, blur 28, brightness 0.55.

## Character cards
4.94 s each in three equal parts, one big cutout per part (white glow, flash and shake on each change), rays and dots turning slowly, name slams in at 0.3 s tilted -6 degrees. Bars slide in: strength at 0.62 s, weakness in part two, "also" in part three. Up to four small cutouts pop up along the bottom and wobble. Text ideas: "strength: aura farming", "weakness: needs one more angle". Keep them kind, short (under 30 letters) and approved by the user.

## Collages
- **Quick** (7.5 s): first photo for 2 beats, then one per beat. Each pops in large, then slides to its place as the next arrives. 7 tiles, some moving clips. Title on beat 12: white line 92, yellow line 92.
- **Ending** (24.2 s): ten group photos, five slow (4 beats each) then five fast (2 beats). Title on beat 32. Slow 5% zoom.
- Tiles fill the whole screen with 5 px dark gaps, rows of 1 to 3. When the title pops: black and white, brightness 0.4, in 0.3 s. Title 132 white capitals, date 50 yellow half a second later.

## Colour grade (`code/grade.py`)
Every clip is measured and corrected first (exposure, black, white, white balance), so different phones match. Then one shared look: soft film contrast, cool shadows, only slightly warm lights, yellows 34% weaker, greens 24% weaker and a bit bluer, skin kept bright, blacks lifted a little. On top: soft glow on lights (28%), light dark corners, fine grain (3).
- Fog, clouds and white walls are pulled to true neutral grey. This is what keeps it "not yellowy".
- Newer iPhone clips are HDR and look washed out unless converted; `build.py` does this by itself.
- If one clip looks off, add `fix=dict(w=[r,g,b], g=.95, sky=.8)` to it instead of changing the shared look.

## Sound
- Whole film -14.8 LUFS, peak -2 dB.
- Music about -22.7 dB, and 13 dB lower while anyone speaks (fading over 0.3 s). Speech about -17.5 dB. Clips' own sound stays quietly under the music (about -26 dB), so it never feels like a slideshow.
- Song changes fade 0.6 s; the last song fades over 3.2 s.
- Effects at low level: shutter on collage photos, a slam on each card, a soft swish on whip and zoom cuts, one cash register on "SUCCESSFUL BARGAINING". About 65 in ten minutes, 42 of them shutters.
- Song plan: joke walk song, one character song, a sunny song for day one, a building song for the ride (drums land on the launch), an easy pop song for food, a soft one for night boats, and one big nostalgic song from the last night to the end.

## Export
4K H.264, about 52 Mbps (3.9 GB for 10 minutes) for YouTube and TikTok. 1080p copy (1.1 GB) for Instagram. Phone draft: HEVC (`hvc1`) 540x960 in two passes, under 30 MB.
