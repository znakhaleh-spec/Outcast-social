# OUTCAST content plan (from 21 Dec 2026; Claude runs Instagram + TikTok, auto-approve on)

## What the numbers say (Buffer, 21 Dec)
| post | type | views | avg watch |
|---|---|---|---|
| "A good fit gets worn again and again" | user's real video | 1,381 | 8.4 s |
| "ALL I WANT FOR CHRISTMAS IS OUTCAST" | user's real video, timely | 954 IG / 311 TT | 8.4 s |
| "The mask stays. The fit changes." | user's clips, edited | 143 (8.9% engagement, 3 shares, 3 comments) | 6.0 s |
| 18 code-drawn format reels (20 Dec) | product graphics | 75-138 each | 1.5-3.7 s |

Lessons:
1. Real people on camera beat product graphics roughly 10x. Graphics lose people in about 2 seconds.
2. Timely hooks work (Christmas).
3. 20+ posts in one day (20 Dec) spread reach thin. Post less, post better.

## Cadence
- Instagram: 2 a day (12:00 and 21:00 Dubai), plus at most 1 extra "wildcard" a week at 16:00.
- TikTok: max 3 a day (API limit), same videos 2 days after Instagram.
- Never 10:00 or 18:00 (old Metricool posts until 26 Dec).

## Weekly mix (14 Instagram posts)
| slots | type | why |
|---|---|---|
| 6 | real footage edits (user's clips: masked character, hood pulls, fits outside) | best views and shares; +1 on 27 Dec (week 2 of results) |
| 4 | retention stories, 30-40 s (hook > loops > payoff > OUTCAST) | best watch time and views; +1 on 27 Dec |
| 3 | proven viral formats: drop hype, "the only X you'll ever need", plain vs ours | 10+ viral examples each in the niche |
| 1 | timely (Christmas, New Year, sale ending Jan 5 as the user posted it) | -1 on 27 Dec: 2 posts, 36 avg views, weakest |
| 1 | WILDCARD: one video that looks like nothing else on the feed | stand out, test new shapes |

Sales push (22 Dec to 5 Jan) still overrides this mix until 5 Jan.

## Weekly results
Buffer sent posts, 20-27 Dec (Dubai), matched to schedule.json. Cells: posts / avg views / avg watch (s) / shares. Not in the five types: 21 pre-plan graphics and sales stories (76 views, 2.4 s, 0 shares). Metrics not yet in are excluded from averages.

| Week ending | Retention story | Real footage edit | Proven format | Timely | Wildcard |
|---|---|---|---|---|---|
| 27 Dec | 5 / 156 / 4.3 / 1 | 5 / 92 / 2.9 / 0 | 10 / 75 / 2.1 / 0 | 2 / 36 / 2.5 / 0 | 0 (w01 still pending) |

Why: retention stories and real footage are the two best types, so they get the extra slots; timely is the weakest at 2 posts and 36 views, and its Christmas window is closing.

## Rules for every video
- First frame moves and has the hook written on it. No slow logo intros.
- Real product only, real logo, no other brands, no invented prices, stats or scarcity.
- Code only (no AI video). Kokoro voice is fine.
- One clear ask: comment a number, or "link in bio".

## Wildcard bank (one a week, never repeat a look)
1. Character select screen: three fits as playable characters with stat bars, cursor picks one.
2. Museum exhibit: the hoodie in a gallery frame with a placard, "Untitled (Stay Different), 2026".
3. Wanted poster for the masked guy: "Last seen wearing...".
4. Weather forecast for fits: "Dubai tonight: hoodie weather".
5. Loading screen: "Downloading new fit... 99%" that glitches at 99.
6. Receipt-free "outfit autopsy": a fit labelled like a diagram, part by part.
7. Lost and found: "Found: one hoodie. Owner: probably different."
8. Silent film: black and white, title cards, piano-free beat.
9. Group chat leak, part 2 (the chat format got watched longest of the graphics).
10. Split-screen "how you think it fits / how it fits" with the real clips.

## Needed from the user (the one thing automation can't do)
5-10 short clips a week of someone wearing the pieces (any phone video, vertical). Real footage is what's working. Without new clips the factory falls back to graphics and stories.

## Review
- Every night (analytics routine): log views and watch time per post.
- Every Sunday: keep the top 2 types, drop the bottom one, write the change here.

## Motion language (from motion-design-skills, installed in `.claude/skills/`)

Every reel follows these rules. Skills to read: `shot-composition`, `animation-principles`, `beat-sync-editing`, `motion-art-direction`, `color-motion`.

- **Safe band:** keep all text between y 250 and y 1555 px (in edit.py terms, captions use y between .13 and .70). Instagram and TikTok UI covers the top ~13% and bottom ~19%. Formula constant: `SAFE_TOP, SAFE_BOT` in `formats.py`.
- **Pacing arc:** establish (slow), develop, climax (fastest cuts), resolve (hold on the logo). Never one flat speed.
- **Cut on the grid:** music is 120 BPM, so cut on 0.5 s steps (0.25 s in the climax).
- **One wow moment** per reel. Flashes and shakes only there, not on every cut.
- **One focal point** per frame. Hierarchy by size, then contrast, then colour.
- **Enters ease out, exits ease in.** One motion personality per reel:
  - Energetic (snappy, overshoot): drop hype, wildcards.
  - Premium (slow, smooth, no bounce): "the only X", stories, versus.
- Check: after rendering, pull 4–6 frames with ffmpeg, tile them with `.claude/skills/_motion-design-skills/contact-sheet.sh sheet.png f1.png f2.png ...`, and look for text outside the band.

## Products available to reels
All real OUTCAST product images, usable by name in any format (`formats.py`, `stories.py`, `reel.py`):
- Hoodies: `hoodie_black_back`, `hoodie_black_front`, `hoodie_pink_back`, `hoodie_sand_back`
- Tees: `stay-different-back`, `stay-different-front`, `tee_em_black_back`
- Sweats: `pants_front`, `pants_back` (originals in `reel-kit/photos/`)
- Baggy shorts (added 21 Dec, from the listing drawings): `shorts_black`, `shorts_cream`, `shorts_grey`
- Caps (added 21 Dec): `cap_black`, `cap_red`, `cap_blue`, `cap_grey`, `cap_white`, `cap_black_red`, `cap_black_grey`
New photos: cut them with `factory/tools/cutout.py` into `reel-kit/cutouts/`; they load automatically.
Every outfit reel should now use a full fit: top + bottom (sweats or shorts) + cap.

## SALES PUSH: 22 Dec to 5 Jan (overrides the weekly mix until 5 Jan)
Goal: first 5 Etsy sales. Playbook: `factory/sales/push-to-5.md`.
- Every reel shows ONE real product, named in the first caption line (e.g. "The black OUTCAST hoodie.").
- Every caption ends: "Link in bio → OUTCAST on Etsy. Sale ends 5 Jan." (drop the sale line after 5 Jan).
- No sci-fi "What if" reels and no wildcards until 5 Jan. They got views but no buyers. Use fit, story, drop hype, colourway and "the only X" formats.
- Full fits where possible: top + sweats or shorts + cap.
- Any clip from the user goes first, edited the same day.
- New products: caps and shorts. Feature each at least twice before 5 Jan.
