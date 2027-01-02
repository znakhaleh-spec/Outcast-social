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
- Checked 27 Dec: the hoodie and cap can now be delivered to the UAE, Saudi, Qatar and Kuwait, like the two adult back print tees and the shorts. The sweatpants, personalized tee and kids tee still cannot.
- **Prices the user gave on 27 Dec 2026, until 25 January:** hoodie from $50.65 (35% off, was $77.93), sweatpants from $47.99 (40% off), everything else 50% off. Offsite Ads are off. Never use $39.99, "50% off" for the hoodie, or "5 January" in a new post. Hoodie link: etsy.com/listing/4641833079.
- 29 Dec: Etsy now ends every sale on 25 January (read from `discount_end_epoch`), so booked "ends 25 Jan" posts are true.
- **Hoodie photos (user, 27 Dec 2026):** the hoodie has a new manufacturer. Use only the new photos in `reels/reelfactory/img/hoodie_*` (cut out from the Etsy listing that day: five colours, front and back).
- **Metricool is out of posts for December** (27 Dec 16:00 Instagram reel refused: "You have reached your Metricool account limit"). Expect its other December posts to fail too: Instagram 29, 30, 31 Dec 16:00/21:00, TikTok 31 Dec 16:00. Post through Buffer instead; check on 1 Jan 16:00 that the January ones go out. Book `neverfit` in schedule.json (29 Dec 16:00) as soon as Buffer has room.
- Done on 28 Dec: every booked post with the old hoodie was remade or replaced, and `reels/motion/products/hoodie_*` now holds the new hoodie too. The masked clip (TikTok 29 Dec 12:00) is real footage, so it stays.
- Never render `scenes/wears.js` (hoodie price per wear) without checking its price first.
- Printify is connected too (26 Dec 2026): `https://api.printify.com/v1/...`, no key header, send a User-Agent. Read only, unless the user asks for a change.
- Do not republish products from Printify, except title and tags as described under Etsy search.
- This repo is public: never write the key, or the shop's private numbers, in it. Compare totals in the chat instead.

## Week check, 27 Dec (Buffer)
- Middle views per TikTok post: 411 with 11 posts in the week, 3 with 53 posts. Instagram: 124 with 13 posts, 117 with 92 posts. It is a link, not proof, but more posts did not help.
- So: at most 2 TikToks a day from us, counting everything already booked that day. That includes the evening ReelFactory booking: skip its TikTok when the day already has 2.

## Etsy search check, 28 Dec (this is the main lever now, not more reels)
- Average reel is about 120 views and shop views barely move. Etsy search is where buyers are.
- Tested 90+ phrases. We are number 1 of 99 for "baggy gym shorts" and 5th of 151 for "pique shorts". We are not in the first 300 for "streetwear hoodie" (236,000 listings), "snapback hat", "back print tee" and most others.
- Few listings = we can be seen: compass star hoodie (82), green undervisor hat (88), globe star shirt (101), unisex baggy shorts (469). How often people search these is not known.
- **Live since 28 Dec 11:40 Dubai:** the user said yes, and new titles and tags went on the hoodie, cap, shorts, both adult back print tees and the sweatpants (`etsy_search_plan.json`; old ones in `etsy_titles_before_28dec.json`). Checked after: prices, photos, description and delivery unchanged.
- How: Printify PUT title and tags, then publish.json with ONLY title and tags true, every other field false. Never publish images, variants, description or shipping. Compare Etsy price and UAE delivery before and after, one product first.
- Every day: `python3 -I etsy_rank.py` and product views. Swap words at most every 2 weeks for one product (first time from 11 Jan), only words that truly describe it. Etsy needs time, so do not change them sooner. Judge by views after 2 to 3 weeks.

## New products, 28 Dec (the user approved all three and the prices)
- Globe Star Sweatshirt `4650084941` $40.99, Star Back Print Zip Hoodie `4650098957` $53.99 (black, white, navy, grey; 2XL $64.99; replaced page 4650079854 the same day to add white), Globe Star Long Sleeve `4650079958` $41.99 (2XL is $3 more, except the zip hoodie). No sale on them, and never add one: the prices are already low. Never write "50% off" or "was" next to them.
- Printify ids: crew `6b3219b3d2cce98945085942`, zip `6b321eca14fde90e030103fd` (provider 39, the only one with white), long `6b3219dad2cce98945085977`. Etsy fee is $0.20 each for 4 months.
- New listings always arrive on Etsy with the front view as first photo and no people photos: Printify's API ignores photo choices. The black back view is the stronger first photo; only the user can move it, in Etsy.
- Check delivery to the UAE after every new listing. Long sleeve: see log.md.
- Do not change their titles or tags before 18 Jan.

## What works, checked 31 Dec 2026 (162 Instagram reels, 116 TikToks, plus Buffer)
- Instagram reaches about 1,000 or more only with a story, a "what if", talking clothes, or a game. Best ever: "Baggy or skinny?" (3,104 views, a choice in the first second plus a voice). Then the odd cap game (1,538) and "what if the whole city woke up identical" (1,533).
- Clips that only show clothes, colours or "comment 1, 2 or 3" stay near 110 views. People who swipe away at once: 25 to 35% on the winners, 60 to 90% on these clips.
- TikTok: since 20 Dec about half of our posts got under 10 views, on days with up to 12 posts. A link, not proof. Keep to 2 a day at most.
- Profile visits: TikTok gives them per day only, Instagram gives none to Metricool or Buffer. The owner has to send Instagram screenshots. Never claim which reel got visits or link taps without them.
- So every new reel: a question, choice or game in the first second, a reason to wait, and the last answer only on our profile. First pair: reelfactory `hunt` (game) and `huntans` (answer). Post the answer first, then the game, or the promise in the game is not true.
- The answer reel's cover must say "LEVEL 3: THE ANSWER" so visitors find it on the grid.

## Sales first (owner, 31 Dec 2026)
- The owner wants orders, not views. Put shop work (search, prices, delivery, trust, product videos) before extra reels.
- Checked against up to 40 Etsy listings for each of 10 searches, US buyer: our prices are in the normal range. US delivery is the gap: we charge $10.49 on hoodies and sweatpants and $12.49 on shorts, others usually $0 to $6, and 38 to 66% of hoodie and sweatpants listings deliver free. Never change delivery without the owner's yes.
- The Drop 002 pages checked have no product video (the older ones checked do). One shop review so far.
- 31 Dec 2026: skills installed in the session folder ~/.claude/skills (gone when the container is replaced, download again): etsy-seo from nexscope-ai/ecommerce-skills (its script only takes data by import, not by command line; most other etsy-* skills there are empty templates), and cro, copywriting, offers, marketing-psychology, product-marketing, pricing from coreyhaines31/marketingskills.
- Check script idea: listings/active by keyword, then listings/batch with BuyerPrice, Shop, Videos.

## Until 5 new sales (owner, 31 Dec 2026)
The owner asked for as much work as possible without them, automated, until at least 5 sales. Count from Etsy's own sales total on 31 Dec (the daily job's prompt holds the start number). At 5 new sales: tell the owner, ask whether to go on, and stop adding new work. Never guess when that will be.
Each day, after the checks below, do ONE piece of work from this list, the first that is due, and log it with the number it should move:
1. A product problem: cannot be delivered, wrong price, sold out colour, missing photo or detail. Fix it if the limits allow, else write it down for the owner once.
2. A product with more than 40 views and no favourite or sale: compare its page with the best sellers for the same search (photos, first line, price, delivery) and prepare the improvement as a draft.
3. Pinterest: pins link straight to the product, so check the next 7 days have one real product pin a day, a different product each time.
4. A reel only in the formats that work (choice, game, "what if", OUTCASTS story), ending on the profile.
5. Every Sunday: views per product this week against last week, and drop what did not move.
**New on 31 Dec, the owner: "You can change anything, but I don't want to lose profit", and they do not want to be included in everything.** So titles, tags, descriptions and prices may be changed without asking: one product at a time, true, streetwear, old text saved first, checked on Etsy after, told to the owner in one line. A price only if the profit check stays above zero for US and UAE buyers, delivery included, and never higher than booked posts say. Still ask first: new designs (pictures), deleting anything, starting or changing a sale, delivery, spending, anything that needs an ID or an account.

## Jobs for the owner's other chat (owner, 31 Dec 2026)
(Since 31 Dec TEN.md, Hands off, wins: nothing for the owner to paste.) The owner wants anything that needs them or Etsy's own website to go to their "UAE delivery" chat. This chat cannot message it. Since 31 Dec there is a helper chat, "OUTCAST Etsy messenger", that passes them on once the owner has said yes there (find it with list_sessions, send_message). Only small Etsy website jobs: sections, banner, photos, videos. If it says no or cannot, give the owner ONE ready message to paste instead. At most once a week, never the same job twice. Check on Etsy whether the last ones are done first.
- 31 Dec: shop sections for the 14 Drop 002 products; banner `listings/etsy-banner.jpg`; black photo first on the plain sweatpants 4642353467.

## Brand voice (owner, 31 Dec 2026)
Act like a streetwear clothing brand: fits, drops, attitude, the OUTCASTS story. No holiday, gift or cute couple marketing.

## Tests to run, one new one a week (owner, 31 Dec 2026: "try new ways, backed ways")
Each test: one change, one number, an end date, then keep or drop. Never two tests on one product at once. With this few visits, say "too early to tell" when it is.
- **A. The product is the thing people watch.** Source: Yang, Zhang and Zhang, "Engagement that Sells" (about 20,000 TikTok ads): ads sell more when the product itself is the engaging part, most of all for fun or cheap products; ads that are only entertaining often sell nothing. So in every new ad the garment does the joke, the choice or the power, and is on screen in the first second. Number: Etsy views of that product in the 3 days before and after. From January.
- **B. Own "star streetwear"** (owner, 31 Dec: streetwear and clothing brand only, no Valentine's or gift angle, ever). Etsy API search, 31 Dec, listings and our place: baggy star sweatpants 62 (3rd), y2k star sweatpants 39 (2nd), y2k zip up hoodie star 95 (5th, 7th), grunge star hoodie 186 (5th, 6th), y2k star hoodie 507 (9th to 11th), graphic streetwear shorts 912 (8th). In the first 100 of these, 5 to 27 products have 20 or more favourites, so people like them. Nowhere in the first 100: streetwear back print tee (23,000), heavyweight streetwear tee, washed streetwear tee, underground streetwear. A shopper may see another order than the API. So push the star pieces first (star sweatpants, star zip hoodie, star hoodies) in reels, pins and captions, with the same words shoppers type. Do not use "opium" (someone else's brand). Titles stay as they are until 18 Jan. Number: views of the star pieces and these places, weekly.
- **C. Choice reels with real products** ("Baggy or skinny?" is our best ever): kids tee 18 Jan, Blueprint hoodie 22 Jan. Number: views against our middle, and views of that product.
- **D. Pinterest pins as streetwear outfits** (star hoodie with baggy sweatpants, black fit, grey fit) instead of plain product photos, each linking to the product. No good study found, and our pins show 0 clicks so far, so drop it if there are still 0 after 14 pins.
- Etsy's own help pages say search rewards listings that get clicks, favourites and orders, and that renewing just for the new listing boost does not work well: never spend money on renewals.
- Skills added 31 Dec (session folder only): social, customer-research, marketing-loops from coreyhaines31/marketingskills. Checked before use, text only.

The month plan is in `JANUARY.md`, and the ten ways a day are in `TEN.md`: read both every day. Where this file says one piece of work a day, `TEN.md` wins until 20 January.

## Every day, in this order
0. Read Etsy first. If total sales went up, tell the user. Check delivery to the UAE again, and prices. Only advertise products that can be delivered to the UAE, with the exact price Etsy shows, until the user says who the reels are for.
1. `git pull` branch `claude/loving-feynman-ruzumi`. Read this file and `log.md` next to it.
2. Buffer list_posts, org `6a6cdeefaba3767824bfa893`, last 7 days, includeMetrics true (save to a file and read it with python: it is big). Leave out posts under 24 hours old. Middle value per channel, then every post at 3 times the middle or more.
   Instagram goal (30 Dec 2026, from the shop owner): only profile visits and website clicks count there. Every Instagram caption ends "tap @outcastae, then the link in our bio"; TikTok keeps "Search OutcastClothings on Etsy". New Instagram reels show "Link in bio @outcastae" at the end.
3. **Claims check** on everything booked for the next 2 days, whoever booked it: look at the frames, not only the caption. Remove a booked post if it says something untrue or not confirmed (restock, sold out, last pieces, reviews, numbers of buyers, a delivery promise, the old hoodie price or "5 Jan", a sale that Etsy no longer shows). Never touch posts that are already live.
4. **Make one reel, only when the next 3 days have a gap** (search comes first since 28 Dec), on the strongest idea, with a different product, look, setting and joke each time. Same idea, never the same video. Order to try: price per wear (tee 27 Dec and shorts 28 Dec done, next: the Stay Different tee, then the cap, with the price Etsy shows that day), "they all went left", then the search-for-it idea. Every 4th day try a brand new idea.
   - Built with code only (`sales-team/reels/reelfactory`, `./build.sh preview NAME`, look at the frames, then `render`). Real product photos, logo straight, print sharp. No AI image or video tools.
   - First second: the product, a number or a question. Ends with the product name. 8 to 11 seconds.
   - Sale words and prices only as Etsy shows them that day. After 25 Jan: none until the user confirms the new price.
5. Check the file (1080x1920, sound, no black frames), commit, push, upload_asset from the raw GitHub url, book it: Instagram at 21:00 Dubai, or the next free time with 2 hours either side. TikTok: only if that day has fewer than 2 posts there. At most 10 booked per channel, never double-post, never YouTube.
6. Add one line to `log.md`: date, idea, product, post ids, and yesterday's reel with its views and watch time. Commit, push.
7. Message to the user: at most 3 short plain sentences. No homework for them. Sundays: views this week against last week, the best reel, and what changes next.

## Limits
Never spend money, change Etsy listings (except titles and tags of the six named under Etsy search), message strangers, invent reviews or customers, or touch branches `main`, `media` or `claude/robot-factory`. If the user says stop, stop.
Turn an idea off when its last 3 reels, each a day old, were all under 1.5 times the middle.

## Colours and delivery, 28 Dec (user asked for white, black, grey, sand, light blue, light pink everywhere)

- Added: hoodie and sweatshirt Sport Grey; both tees Sport Grey and Sand; sweatpants Sand; kids tee Light Blue and Light Pink; long sleeve White, Grey, Sandstone, Chambray. New colours cost and sell the same as the old ones.
- The factory does not have: zip sand, light blue, light pink; sweatshirt light pink; sweatpants light blue, light pink; kids sand; cap sand, light blue, light pink; shorts light pink (and white: Bone and Arctic are closest); personalized tee light pink. Never write that these exist.
- Delivery, checked 28 Dec 15:31: all 11 products now give a UAE delivery price (the user fixed the last four in Etsy) and shipping prices were raised on purpose. Do not lower them or match them to Printify. The user says Europe is paused on purpose: do not treat it as a mistake.
