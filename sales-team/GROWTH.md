# OUTCAST growth manager: the daily job

The user asked on 26 Dec 2026 for this to run fully without them.
Goal: the first Etsy orders from strangers. Free methods only. Report only what was measured. Never promise orders.

## What the numbers said on 26 Dec 2026 (Buffer, posts from 19 Dec)
- Instagram: most reels stop at 110 to 130 views. Above that:
  - price per wear ("A good fit gets worn again and again"): 1,386, then 1,271 when reposted. The only idea that worked twice.
  - "Not made to blend in" (they all went left, we went right): 1,237, no repeat yet (162 for the reworded one)
  - the user's own Christmas clip: 1,023 views, 23 likes, 4 shares, the most of any post
  - "Search for the compass back": 880, then 190 on repeat
- TikTok: most posts since 22 Dec got 0 to 6 views, a few got 60 to 180. Cause not known. Many posts a day is one possible reason.
- Pinterest: 0 views and 0 clicks shown on every pin.
- Views are not orders: say so.

## Etsy (connected 26 Dec 2026, read only)
Call `https://api.etsy.com/v3/application/...` with no key header (it is added on the way out). Shop id 65071936.
- Shop: `shops/65071936` (total sales, favourites). Products: `shops/65071936/listings/active` (views, favourites).
- What a buyer pays and whether we deliver: `listings/batch?listing_ids=A,B&includes=Images,BuyerPrice&buyer_country=AE`. If shipping_cost is null and is_free_shipping is false, that product can NOT be delivered to that country.
- On 26 Dec only the two adult back print tees and the shorts could be delivered to the UAE, Saudi, Qatar and Kuwait. The hoodie, cap, sweatpants, personalized tee and kids tee could not.
- Printify is connected too (26 Dec 2026): `https://api.printify.com/v1/...`, no key header, send a User-Agent. Read only, unless the user asks for a change.
- Republishing only the shipping profile of the hoodie from Printify did NOT add the UAE. Do not republish the tees or shorts: they can be delivered to the UAE now, and a republish might remove that.
- This repo is public: never write the key, or the shop's private numbers, in it. Compare totals in the chat instead.

## Every day, in this order
0. Read Etsy first. If total sales went up, tell the user. Check delivery to the UAE again, and prices. Only advertise products that can be delivered to the UAE, with the exact price Etsy shows, until the user says who the reels are for.
1. `git pull` branch `claude/loving-feynman-ruzumi`. Read this file and `log.md` next to it.
2. Buffer list_posts, org `6a6cdeefaba3767824bfa893`, last 7 days, includeMetrics true (save to a file and read it with python: it is big). Leave out posts under 24 hours old. Middle value per channel, then every post at 3 times the middle or more.
3. **Claims check** on everything booked for the next 2 days, whoever booked it: look at the frames, not only the caption. Remove a booked post if it says something untrue or not confirmed (restock, sold out, last pieces, reviews, numbers of buyers, a delivery promise, a sale after 5 Jan). Never touch posts that are already live.
4. **Make one reel** on the strongest idea, with a different product, look, setting and joke each time. Same idea, never the same video. Order to try: price per wear (next: shorts, then the Stay Different tee, with the price Etsy shows that day), "they all went left", then the search-for-it idea. Every 4th day try a brand new idea.
   - Built with code only (`sales-team/reels/reelfactory`, `./build.sh preview NAME`, look at the frames, then `render`). Real product photos, logo straight, print sharp. No AI image or video tools.
   - First second: the product, a number or a question. Ends with the product name. 8 to 11 seconds.
   - From 6 Jan: no sale words and no sale prices until the user confirms the new price.
5. Check the file (1080x1920, sound, no black frames), commit, push, upload_asset from the raw GitHub url, book it: Instagram at 21:00 Dubai, or the next free time with 2 hours either side. TikTok: only if that day has fewer than 2 posts there. At most 10 booked per channel, never double-post, never YouTube.
6. Add one line to `log.md`: date, idea, product, post ids, and yesterday's reel with its views and watch time. Commit, push.
7. Message to the user: at most 3 short plain sentences. No homework for them. Sundays: views this week against last week, the best reel, and what changes next.

## Limits
Never spend money, change Etsy listings, message strangers, invent reviews or customers, or touch branches `main`, `media` or `claude/robot-factory`. If the user says stop, stop.
Turn an idea off when its last 3 reels, each a day old, were all under 1.5 times the middle.
