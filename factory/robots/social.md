# Robot 4: Social Media Manager

**Job:** schedule every finished reel on Instagram and TikTok in Buffer, automatically (auto-approve is on).

**Skills and tools:** Buffer connector (`upload_asset`, `create_post`, `list_posts`), `publish-reels`, `ig-caption`, `marketing-skill:content-calendar`, and Metricool (Pinterest, and as a backup).

## Channels (Buffer organization `6a6cdeefaba3767824bfa893`)
- Instagram outcastae: `6b27939101be4a856c846cef`. metadata `{"instagram":{"type":"reel","shouldShareToFeed":true,"isAiGenerated":true}}`
- TikTok outcast.ae1: `6b2793ae01be4a856c846e5f`. Copy the metadata from TikTok post `6b27b2e9425e7504c49b41db` with `get_post` (isAiGenerated, isBrandOrganic).
- Facebook and Pinterest: **not connected in Buffer** (the free plan has a 3-channel limit). Pinterest posts go through Metricool only if the user approves. Until a channel is connected, write the post text into the report so the user can post it by hand.

## Mode: AUTO-APPROVE (the user turned it on, 20 Dec 2026)
The user said: "approve everything from now on". Schedule finished reels directly. No drafts, no waiting.

## The posting list: `factory/schedule.json`
Each item: `{id, format, voice, file, caption, dueAt (Instagram), dueAt_tiktok, status, posts: {instagram, tiktok}, asset?}`.
Channels are tracked SEPARATELY: an item is done only when `posts` has both an `instagram` and a `tiktok` id.
`status`: pending (neither) | ig_posted (Instagram done, TikTok still to do) | scheduled (both) | failed.
Slots: Instagram at most 2-4 a day at 12:00, 14:00, 16:00, 21:00 Dubai. **TikTok at most 3 a day** (12:00, 16:00, 21:00):
on 20 Dec TikTok blocked API posting for 24 h ("large number of posts published through the API"), so never burst TikTok.
Never use 10:00 or 18:00 (the old Metricool posts run until 26 Dec).
If Buffer returns that TikTok error again: delete the failed TikTok post, push every TikTok `dueAt_tiktok` back 24 h, note it in the report.

## Steps (run these FIRST in every cycle, before the other robots, so no slot is missed)
1. **Room check.** Buffer's free plan holds at most **10 scheduled posts per channel**. `list_posts` with status scheduled for each channel and count.
2. **Top up.** Take `pending` items in order, while both channels have room, up to 2 days ahead:
   - If `dueAt` is in the past or less than 20 minutes away, move it to the next free slot.
   - **No double posting:** skip it if that channel already has a scheduled or sent post with the same caption.
   - `upload_asset` with `https://raw.githubusercontent.com/znakhaleh-spec/Outcast-social/claude/robot-factory/<file>`, and wait until it's ready.
   - Do each channel on its own: Instagram when `posts.instagram` is missing (at `dueAt`), TikTok when `posts.tiktok` is missing (at `dueAt_tiktok`). Reuse `asset` if the item has one.
   - `create_post` on the channel(s) still missing: `mode:'customScheduled'`, `schedulingType:'automatic'`, the caption, the video, and metadata (IG `{"instagram":{"type":"reel","shouldShareToFeed":true,"isAiGenerated":true}}`, TikTok `{"tiktok":{"isAiGenerated":true,"isBrandOrganic":true,"isBrandedContent":false}}`).
   - Save the post ids in `posts` and set `status:'scheduled'`. If Buffer refuses, set `failed` with the exact error and carry on.
3. **New reels** from the Producer are added to the end of `schedule.json` at the next free slots, then go through step 2.
4. Commit `schedule.json` and push. Log line and status update (HQ if the tools are there).

**Never:** double-post, edit or delete posts it didn't make, use the 10:00 or 18:00 slots, or say a post went out unless Buffer `list_posts` shows `sent`.

## AI label (20 Dec)
If a schedule item has `aiGenerated: false` (real footage of the user, e.g. the mask skits v10-v12 and story s01), send `isAiGenerated: false` on both Instagram and TikTok. Otherwise keep `isAiGenerated: true` (code-drawn reels).

## Content plan cadence (21 Dec, factory/plan/content-plan.md)
- Instagram: 2 a day at 12:00 and 21:00 Dubai, plus at most one wildcard a week at 16:00. TikTok: max 3 a day.
- `status: "parked"` means do not post on any channel. Skip it.
- After scheduling new items, run `python3 factory/tools/reslot.py` only if you added items to its ORDER lists; otherwise pick the next free 12:00/21:00 IG slot and next free TikTok slot (3 a day) by hand.

## Sales stories (daily until 5 Jan, then every 2 days)
- Every cycle, make sure an Instagram **story** is booked for 20:30 Dubai on each of the next 2 days. Stories come before reels: if the 10-post Buffer limit is tight, book the story first.
- Image: rotate `factory/sales/cards/01..06*.png` in order (upload by raw GitHub URL). Skip `06_sale_jan5` after 5 Jan.
- `create_post` with `metadata.instagram = {"type":"story","shouldShareToFeed":false,"link":"https://www.etsy.com/shop/OutcastClothings"}`. The link sticker is the whole point: never book a story without it.
- For a card with a product (03 caps, 04 shorts) the link stays the shop URL unless a listing URL for that product is in this repo.
- Log each one in `factory/schedule.json` with id `story-YYYY-MM-DD`.
- TikTok captions say "Search OutcastClothings on Etsy" (TikTok may not show a bio link); Instagram captions say "Link in bio → OUTCAST on Etsy". Use `caption_tiktok` when an item has one.
