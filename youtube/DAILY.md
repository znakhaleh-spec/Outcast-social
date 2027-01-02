# Two "In this town" Roblox stories a day for YouTube

**THREE** new videos every day from 2 Jan 2027 (the user that day: "from 2 videos a day for the YouTube shorts. Make it 3 videos a day. Okay? Find the best times to post."; before that two, from 25 Dec 2026), on the user's channel **Crazy Town Creations** (`UCg0by8lEIhhwyRSUtwaIukA`). The user asked for this on 24 Dec 2026: "every single day you make at least one Roblox story video and then you post it onto YouTube", in the same style as their older videos. Then, the same day: "make 2 videos per day for YouTube", "use real Roblox characters", "don't make it look flat", and "fix the hair the eyes the expression".

**Slots, Dubai time, from 2 Jan 2027:** `a` at **17:00** (8 am New York), `b` at **21:00** (noon New York, 5 pm London), `c` at **01:00 in the night after** (4 pm New York, after school). **Slot c belongs to the day before:** the 01:00 video on 3 Jan is `2027-01-02-c`.
Why: 60% of the views come from the US, then India, the Philippines and the UK (channel numbers, 19 Dec to 1 Jan). The old 13:00 was 4 am in New York, and the only two town videos that got no views (4 and 2) both went up at 13:00. On 10 Jan compare the three times as well as the genres; move a slot that is clearly behind. Times change with the US clocks on 14 March 2027.
**Zapier limit:** the trial ends 3 Jan 2027, then the free plan: 100 tasks a month, resets on the 10th, and from 5 Jan every Zapier call costs 1 task. 3 uploads a day are about 90, so since 2 Jan uploads go the direct way (step 8) and Zapier is ONLY the backup, one call each, no reports or lookups (views come from `study.py`, the feed from `curl`). Never upgrade or pay. If an upload is refused for the limit, stop and tell the user.
**Low usage:** 3 videos must not cost 3 times the work: reuse the sets, people and props that exist, one TikTok look a day covers all three stories, one picture check before filming, full quality film as always.
 Runs start about 40 minutes earlier to make the video. Each run makes and posts only its own slot.

**The look (built into the engine, keep it):** Roblox's own official blocky body, thick streaky hair locks, bold classic faces, cameras at an angle, bending elbows and knees, soft shadows, blurred background. Do not send test videos to the user or the channel. **Music:** always "Moon Unit" by HoliznaCC0 (`engine/music.mp3`, CC0 public domain, https://freemusicarchive.org/music/holiznacc0/public-domain-lofi/moon-unit-lofi-reflection-dreamy/, added automatically). The user chose it on 2 Jan 2027 ("Use song 1"). The old own theme stays in `engine/theme.py`, unused. "Numbers" by TEMPOREX only if the rights holder gives a real written yes. Never use the song "Numbers" by TEMPOREX or a copy of it. The user saw all 21 characters on 24 Dec 2026 and said "keep them like that": do not change how they look unless the user asks.

**THE VOICE NOW (the user, 2 Jan 2027: this wins over voice C and everything below about voices):** "Use that Adam, the free Adam. Make sure it feels like the Adam that we actually see." In the story file: `"voice": "adam"`. That is Kokoro's own free voice am_adam (Apache 2.0, free, commercial use allowed), not a clone; never ElevenLabs (costs money). `engine/voice.py` sets it to what three viral town videos measured: 3.3 to 3.75 words a second over the whole video, 5 to 5.5 inside a sentence, about 0.4 s between sentences, about 5 words a sentence, every line starts high and falls at the end, only the chant stays high, level volume. So: short sentences that end in a full stop, no long winding ones, `calm` for most lines, other feelings only where something really happens. Laughs (`Hahaha!`, `Hehehe.`) and a real whisper stay.

**The narrator voice (the user, 1 Jan 2027, late evening: this wins over all earlier voices):** "Make it with C, but make it slower. Only the speed, the pitch is good, just make the speed a tiny bit slower. Make pauses, laughs, giggles. Make sure there's expressions. Make the videos from now on with voice C." In the story file: `"voice": "viral:C"` (old, replaced 2 Jan). `engine/voice.py` does the rest: a deep free voice spoken slowly, then sped up 1.42 times so the pitch rises, the trick the big TikTok videos use. It goes sentence by sentence with a small pause after each. Write `Hahaha!` or `Hehehe.` as its own sentence for a laugh or a giggle (1 to 3 a story, recordings in `engine/laughs/`), and change the feeling often with `parts`. Takes about a minute. Do not use `human:Aiden` or `am_puck` any more.

**The voice acts (the user, 28 Dec 2026, from 29 Dec on, every video):** "keep the voice the same, but match its expressions depending on the video. And also when it whispers, make the volume like it's whispering and it sounds like it's whispering, because the viewer can feel like they're inside the story." Always the voice above, and every line gets a `feel` that fits the moment. When it changes inside a line use `parts`: `[["I ran to my mom.","scared"],["Mom! He has a face!","shout"]]` (joined with spaces they must equal `say`).
- Feelings (`engine/feel.py`): calm spooky scared shout happy relief shock sad whisper.
- Whisper where the kid would really whisper: secrets, hiding, the thing nobody else noticed, the line before the twist. 2 to 4 short whispers a story, never the first line, never a whole paragraph. The music drops by itself. No loud `sfx` on a whispered line.
- Spooky for the rule, calm for plain facts, relief for "I was safe", shout only when somebody really shouts, shock for the twist. No more than 2 neighbouring lines with the same feeling.

## Rules
- These videos go to **YouTube only**. Never Instagram, TikTok or Pinterest. Never OUTCAST, a shop, a logo or a product in them.
- Made with this code only. No AI image or video generators. Spend nothing: if any tool asks for payment, an upgrade or a new plan, stop and report it.
- One upload per slot per Dubai date, never two for the same slot. No upload if a check below fails: report it instead.
- Every story is new and made up by you. No real people, brands, songs or known characters. Do not claim to be Roblox or show its logo.
- Family friendly and kind: nobody is hurt, no weapons, no scary gore, no dangerous stunts a child might copy, no jokes about looks, skin, religion or money problems.
- Work and push only on branch `claude/loving-feynman-ruzumi`. Never touch `main` or `media`, no pull requests.

## TikTok first (the user, 1 Jan 2027: this wins over every older recipe below about ideas, length, captions and the cast)
"instead of making your own idea, go to TikTok and then analyze and then look at the best video ideas and the voice and everything, and then make it." And: "If you want to use the exact characters as they show, you don't have to make your own characters."
- **Before writing, look at what is big right now** (about 5 minutes): one or two web searches ("in this town" TikTok most viewed, this week), then `cd /tmp/town && NODE_PATH=$(npm root -g) node <this folder>/engine/tiktok.js @name/video/ID ...` for 3 to 6 links: it prints views, length, shares and saves, and writes the spoken words to `<ID>.vtt`. Only public pages, no login, and no getting around a block. Pick the strongest shape, then write our own story in it. Say in the log entry which video it follows (`"follows"`).
- **What we take:** the kind of rule, the order of the beats, the length, the pace, the captions, the kind of voice, the cast. **What we never take:** sentences, jokes, the ending, words printed on their clothes, channel names, the recording, their voice or pictures. YouTube stops paying channels for copies.
- **Measured on 1 Jan 2027 (TikTok's own counters):** @larpniverse "everybody goes out partying except me" 123.8M, 75 s; "Everybody says HUSS" 68.9M, 75 s; @synelite1 "everybody huss, except me" 27.9M, 63 s; @thedrizzleshow (burger job) 14M, 91 s; @synelite1 party 13M, 60 s; @nr1chad "everybody plays video games except me" 5.4M, 69 s. Newer, weaker: "anything you bury grows into a tree" 2.4M, 94 s; "the longer you sleep the stronger" 1.6M, 92 s; "age changes every day" 0.9M; a voice stealing creature 0.6M. **Comedy with "except me" is far ahead; horror is behind.** The HUSS chant itself is worn out since early December: use the shape, with a new chant.
- **The beats, in order:**
  1. "In this town, everybody ___, except me." then the chant (a sound said three times, our own: clink, snip, tap...). First 4 seconds.
  2. "You see," three or four townspeople living the rule, one quick visual joke each (baker, mailman, grandma, mayor, best friend, even the dogs).
  3. "But not me." What the kid does instead, with the chant.
  4. "Then came the biggest ___ of the year." Everybody laughs or something breaks.
  5. The kid solves it with that one odd skill. Silence.
  6. The next day the whole town has changed: the chant comes from everywhere.
  7. The flip: now the kid is the exception the other way round. Last line is a callback joke that leads into the first line again.
- **Length 55 to 78 seconds**, 180 to 230 words, 30 to 40 shots (a cut about every 1.6 seconds). If the percent watched drops under 60, go shorter again.
- **Captions:** `"caps": "word"` in the story file: one word at a time in the middle. Since 2 Jan they are small, white and lower case like the big ones; give the chant word in `"chant": ["huss"]` and it stays loud (HUSS!).
- **The look (the user said "Use this look", 2 Jan 2027; it is built into `engine/scene.js`, nothing to set):** round heads, hats low over the eyes, soft bodies with cuffs, hoods, pockets and shoes, sculpted hair, matte soft colours, houses with porches and lit windows at night, hills, camera a step back. Never go back to the shiny square look. Our kid wears a **smiley** on the blue hat and white stripes on the hoodie; never the yellow star, the "in this town!" print or any other mark of another creator. Use real view counts to pick the story (`engine/tiktok.js`) and name them in the log.
- **Cast like the hits:** kid in a blue beanie and blue hoodie, best friend Milo in a red cap and red hoodie, grandma, mayor in a top hat, baker, mailman. Copy `cast` from `stories/2027-01-02-a.json`. Nothing printed on the clothes except our own smiley and stripes.
- **Voice:** see below; flat and sure for the rule, as if it was normal. The rule is the joke.
- **Genres:** keep the day's genre in the table, told in this shape where it fits.

## A new genre every day (the user, 29 Dec 2026: this wins over every older recipe below)
"make sure every day you test out a new like genre. Like it's still like the same style, same animation, same everything for the Roblox videos, but like just try out different genres and see which one works the best, and whatever works the best you just keep using it."
- **Only the kind of story changes.** Same look, characters, voice, music, captions, and "In this town" opening.
- **One genre a day, all three slots** (three different stories), so each genre gets fair tries. Set `"genre"` in the story file and in the log entry, in exactly these words:

| Day | Genre | What it is |
|---|---|---|
| 29 Dec | challenge | last one to do something wins a prize |
| 30 Dec | superhero | the kid gets one odd power, with one catch |
| 31 Dec | time travel | a clock, a door or a phone call from tomorrow |
| 1 Jan | detective | who did it? Clues the viewer can spot, answer in the last line |
| 2 Jan | rich and poor | a kid gets one million dollars or a tiny job turns huge. Never laugh at anyone for having little |
| 3 Jan | emotional | a friend, grandma or a dog, with a warm surprise ending |
| 4 Jan | school drama | new kid, secret club, teacher with a secret |
| 5 Jan | adventure | a map, a hidden door, a trip under the town |
| 6 Jan | robots and space | a robot, a visitor from space, a machine that gets it wrong |
| 7 Jan | game show | choose door one or two, and the viewer picks along |

- **Crazy (the user, 1 Jan 2027: "Try something like crazy, like for example, like grandmas rule the gym... something really, really, really, really crazy"):** genre word `crazy`. **First one: 1 Jan slot b, "In this town, GRANDMAS rule the gym"**. Go far past normal: start mad and get madder every line (grandma lifts a bus with one finger, tea instead of water, knitting needles as weights, the strongest man in town begs to join, the town is pulled somewhere by 100 grandmas), everything SEEN on screen, and a last line that tops it all and leads back to the first. Funny, never mean about old people: the grandmas are the coolest in town. No lifting a child could copy and get hurt.
- **8 Jan:** slot a = the second detective story, slot b = the second crazy story (a brand new mad idea, not grandmas). Slot c = a second time travel story (its first got stuck at 2 views, so it had no fair try). So all get two fair tries before the comparison, which moves to **10 Jan**, when they are over a day old.
- Already tried: **mystery** (the "NEVER" stories: 2,500, 1,285, 1,119, and one stuck at 2 that YouTube never showed) and **silly habit** (1,214 to 1,487).
- **Compare fairly:** `python3 engine/study.py` prints the average per genre, counting only videos over a day old and leaving out any under 50 views (YouTube never showed those). Both videos of a day count, never one lucky video alone.
- **No early winner (the user, 1 Jan 2027: "analyze the videos on YouTube and see what worked the best. But first you have to try out every genre"):** every genre in the table gets its day with all slots before any is chosen, whatever the views. On 10 Jan, when the last one is over a day old, compare all of them, tell the user the ranking with the views, then use the best.
- **After the list (from 10 Jan; on 9 Jan use the best so far):** the genre with the best average takes slots a and b, the second best takes slot c, with a new story each time. If its last 4 videos average under half of its best days, use slot b to test new genres again.
- What stays true for every genre: the rule or prize in the first 2 seconds, 100 to 130 words, a new fact every line, a twist in the last sentence that leads back to the first, all the safety rules above. The night, the monster and "NEVER" are only for mystery.
- Final message each day: name the genre being tested. When a winner is chosen, say which and its views.

## Study what went viral, then make more of it
The user, 24 Dec 2026: "study which ones went viral. And then whatever went viral, you like make the same theme of that question, so viewers can keep engaging."
- Every run, before writing: `python3 engine/study.py`. It ranks all videos by views and marks a **HIT** (a day old, 500+ views, and either 3 times the middle video or 1,000+ views).
- (Until the 6 mystery stories are counted, the section "Going bigger" below decides both slots.)
- **Slot a = more of the winner.** Take the strongest hit of the last 14 days (if none, the best hit so far). Write a NEW story with the same theme and the same shape: same kind of rule, same kind of title, same kind of thing to see. Never the same rule, joke or ending, and never a "part 2": those got 3 and 7 views.
- **Slot b = a new idea**, to find the next winner. If two different themes are hits, slot b uses the second one, but at least 2 slot b videos a week stay brand new ideas.
- A theme is worn out when its last 3 videos were each a day old and got under a fifth of the hit's views: go to the next best hit, or a new idea.
- Judge only videos over a day old. Do not guess why something worked beyond what the numbers and the video show.
- What worked so far: "every broken promise makes your head bigger" got 1,236 views when the other videos had 3 to 7. Theme: **a bad habit changes your body in a silly way you can see.**
- Describe the theme in the story file and in the log (`"theme"`), in the same words each time, so the ranking can group them.
- Sundays, slot a: add two lines to the final message: the week's best video with its views, and what theme comes next.

## Going bigger: what the million-view videos do (researched 26 Dec 2026; the full recipe for the mystery genre)
The user, 26 Dec 2026: "they're only getting like in the 1K, 2K spot. So I needed to go up because the whole goal of this is to make money." Then, about the character in the first mystery story: "Make that yellow guy scarier make him a monster".
- Every silly habit video stopped at 1,240 to 1,470 views whatever the rule. The broken promise video was watched only 46% of the way (26 of 56 seconds).
- Similar channels' biggest: "Nobody Steps on the Ground" 17M, "Sleeping Inside Is DEADLY" 8.3M, "Walking Alone Is DEADLY" 8M, "You Are Not Allowed To Speak" 7.2M, "Every Door Has a Line of Salt" 6.9M, "You Forget Everything When You Turn 12" 2.8M. Copy the shape, never their rule, plot, words or monster.
- **Shape (for mystery):** a rule with danger or a secret behind it, one kid, one night, one question the viewer needs answered, and a twist in the last line.
  1. 0 to 2 s: the rule, with the threat already on screen. No town view, no greeting.
  2. What happened to someone who broke it (one detail, like toast that is still warm).
  3. The kid's turn: something goes wrong. Short sentences, a new fact every line, no list of townspeople.
  4. False relief ("I was safe"), then a line that changes everything.
  5. The twist is the last sentence, and it leads straight back into the first line so the video loops. `tail` 0.15. No cheering, no moral.
- **100 to 130 words, 30 to 40 seconds.** `night` 1, one monster or mystery with a look people remember. See `stories/2026-12-27-a.json` (face `monster`, look `claws`, horns through `wear`).
- Spooky, never cruel: no blood, nobody hurt on screen, no weapons, nothing a child could copy and get hurt. If several get reported or limited, stop and tell the user.
- Every story needs its own plot, monster and ending: YouTube does not pay channels whose videos look made from one template.
- Theme names: "a rule you must never break", "only I am different", "a secret about the town". Title: `In this town, <the forbidden thing> 😨`.
- After 6 of them, compare with the silly ones (views and percent watched) and give both slots to whichever is ahead.
- **Percent watched:** on Sundays make one Zapier read, `youtube_get_report` (report_type `video_top`, report_breakdown `Channel`, metrics views, averageViewDuration, averageViewPercentage, likes, shares, subscribersGained, sort_by `-views`, channel id above, last 14 days; numbers lag about 2 days). It used 0 tasks on 26 Dec. Aim over 80%. Where a video is low, make the next ones shorter and faster.
- The money goal: YouTube asks for 1,000 subscribers and 10M Shorts views in 90 days (20M for anyone joining from 1 Feb 2027). 500 subscribers and 3M views opens fan funding only.

## Steps (about 25 minutes)
1. `D=$(TZ=Asia/Dubai date +%F)`, `S=a`, `b` or `c` (the scheduled message says which), `N=$D-$S`. **For slot c the run starts after midnight, so D is yesterday:** `D=$(TZ=Asia/Dubai date -d '12 hours ago' +%F)`. If `log.json` already has an entry for D and this `slot` **with a `youtube` link**, stop: this slot is done. If that entry has only `uploading: true`, an earlier run may have uploaded: look at the channel feed (step 8) and do not upload again unless the title is certainly not there after 10 minutes.
2. `W=/tmp/town; ./engine/setup.sh $W` (from this folder).
3. If `videos/$N.mp4` already exists, it was made and checked before: go to step 6. If `stories/$N.json` exists, use it. If not, write it (see below). Run the study above, take today's genre from the table (or the winner), then read `log.json` and do not repeat a rule, twist or ending already used.
4. `./engine/make.sh stills stories/$N.json $W`, then **look at** every `$W/sheet*.jpg` (Read tool). One picture per shot, in order. Fix and redraw until each is clearly right: nobody cut off or hidden, hats sit on the hair, the picture shows what the words say, sizes make sense, captions do not cover a face.
5. `./engine/make.sh video stories/$N.json $W videos/$N.mp4` in the background (about 8 minutes).
6. Check: `./engine/check.sh videos/$N.mp4 stories/$N.json $W` must end in `ALL OK`, and look at `$W/check.jpg`.
7. Remove videos older than 3 days from `videos/`, add `{"date","slot","title","theme","genre","rule","ending","uploading":true}` to `log.json`, commit and push story, video, log and `views.json`.
8. **Wait for the time**: do not upload before 17:00 (slot a), 21:00 (slot b) or 01:00 (slot c) Dubai. If it is earlier, wait with one background command that sleeps until then. If it is later, upload at once. **Upload with YouTube's own system (the user, 2 Jan 2027: "Set up YouTube direct"; connection checked that day, signed in to the right channel). This replaces "through Zapier" in the scheduled messages.** After the video and story are pushed and it is time: put `upload $N` in `youtube/upload/job.txt` (one line), commit, push. GitHub runs `youtube/upload/yt.py` with the keys from its encrypted secrets (never ask for or print them). Read the result (about 1 minute): `gh api "repos/znakhaleh-spec/Outcast-social/actions/runs?head_sha=<commit>"`, then the job's log with `gh api repos/.../actions/jobs/ID/logs`, looking for `UPLOADED <link>` or `ALREADY THERE <link>`. It refuses a second video with the same title and any other channel. If job.txt already holds the same line, add a number behind it (`upload $N 2`). `SIGN-IN FAILED`: use the backup and tell the user. `UPLOAD UNCLEAR`: look at the channel feed first. **Backup only, when the direct way says it failed and the feed shows the title is not there:** Upload with the Zapier connector: app `YouTubeV4CLIAPI`, action `upload_video`, tool_name `youtube_upload_video` (use `inspect_zapier_actions` once if needed). Params: `title`, `description`, `tags` from the story; `video` = `https://raw.githubusercontent.com/znakhaleh-spec/Outcast-social/claude/loving-feynman-ruzumi/youtube/videos/$N.mp4`; `privacy_status` "public"; `category_id` "1"; `made_for_kids` false; `default_language` and `default_audio_language` "en". First open the raw URL with `curl -sI` and wait for 200. If the call errors or times out, **do not call it again** until the feed shows the title is not there: `curl -s "https://www.youtube.com/feeds/videos.xml?channel_id=UCg0by8lEIhhwyRSUtwaIukA"`. **One Zapier call per upload and no other Zapier calls except the Sunday report**: the free plan has 100 a month and two videos a day use about 62.
9. Check the link opens (`https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=ID` gives 200 and the channel name). Put `youtube` (the /shorts/ link) in the log entry, remove `uploading`, commit and push.
10. Last message to the user, in plain short words: the title and the link, or what went wrong and the one thing they need to do.

## The older silly recipe (only when the numbers say it is ahead)
150 to 185 words, which gives 42 to 55 seconds, never over 59. Short sentences, first person, told by a kid.
1. **Rule**, in the first 3 seconds: "In this town, every time you ..., ... ." One everyday habit, one silly thing you can SEE (size, floating, colour, things appearing). The first shot is the town from above, then the rule happening.
2. Small example, big example.
3. Two or three townspeople who broke the rule, each with a visual joke (mayor, dad, grandma, teacher, baker).
4. "Me? I never ..."
5. Then one day it goes too far: the whole town has the problem. Use `musicTense`.
6. The kid fixes it with something kind and simple, shown in 2 or 3 quick shots.
7. Everybody cheers. "Now everybody ..."
8. Last line is a small joke that breaks the rule again: "Except my dad. He ..."

Title: `In this town, <rule> 😳` (under 90 letters). Description: 2 or 3 story lines that stop before the ending, a question for the comments, then `#inthistown #roblox #shorts`.

## Story file
Copy the shape of `stories/2026-12-25-a.json`. Top: `title, theme, description, tags, voice` (see "New narrator voice"), `musicTense` [first line, last line], `tail` (seconds held at the end), `cast` (new people: `{"like":"friend","hairc":"#..."}`), `lines`.
Line: `say`, `feel` or `parts` (how it is said, see above), `key` (words shown in yellow), `pause`, `shots` (1 to 3; aim for a new shot every 1.5 to 2.5 seconds, 24 to 32 in all).
Any number can be `[from, to]` to move during the shot.
- **Shot**: `place`, `cam`, `cast`, `props`, `len` (share of the line), `sfx`, `sfxAt` (0 to 1), `fx`, `night` (0 to 1), `focus` (follow one person), `lookX`, `lookY` (height to aim at), `dist` (0.5 = twice as near), `up`, `orbit` (camera angle; it is angled by default, 0 is straight on), `push`, `pull`, `shake`, `crop`, `capY`.
- **place**: street home hall school shop bedroom beach park square playground sky void
- **cam**: close face mid full wide low high top aerial side. Groups are framed by themselves. For tiny people use `full` with `dist` about 0.5 and `lookY` at their height (an adult is 5.3 tall, times `size`).
- **cast**: `who, x, y, z, pose, face` (or two faces `["bored","shocked"]`), `talk` (mouth moves), `size`, `head`, `headTall`, `headWide`, `wide`, `tall`, `turn`, `spin`, `float`, `shake`, `pop`, `tint` (head colour), `hold` (prop), `wear` (props on the head: `{"name":"plant","pos":[0,1.2,0],"scale":0.8}`, or `"on":"body"`), `look` (change clothes), `extra` (ignore when framing), `ghost` (1 solid, 0 invisible, 0.25 see-through; `[1, 0.2]` fades; no shadow, what they `hold` stays solid), `freeze` (a number of seconds: the person holds that moment of the pose like a statue).
- **who**: kid dad mom grandma grandpa mayor friend girl bully teacher baker police doctor farmer boss v1 v2 v3 v4 v5 v6
- **pose**: stand wave clap (once, hands stay together) cheer shrug point hold think talk run walk sit panic sad dance lie fly carry hug cry cover
- **face**: monster happy smile neutral worried shocked scared sad cry angry smug bored laugh grin sleepy love dizzy money sick
- **hair**: none swoop short long pony bun puffs curly spiky. **hat**: none top cap flat chef police beanie crown party helmet bow headband. **shirt**: plain stripes stars hoodie suit floral apron overalls police heart coat (colours `a`, `b`, `hairc`, `hatc`, `legs`, `shoes`, `skin`)
- **props**: car bus phone umbrella sofa bed table chair desk tv book clock trophy coin cash gift cake pizza icecream burger apple ball balloon bucket broom rope key camera mic ladder door crown box letter heart star bulb bomb rocket dog cat egg chicken cloud sun moon rock cone lamp cage tree plant, plus sign, banner and screen with `text`. Each takes `x, y, z, scale, turn, spin, rx, rz, color, pop, fall, float`.
- Anything else: `{"make":[{"shape":"box","size":[2,1,1],"pos":[0,0.5,0],"color":"#f00"}, ...]}` with box [w,h,d], ball [r], cyl [top r, bottom r, height], cone [r, h], ring [r, thickness], `rot`, `glow`.
- **sfx**: pop whoosh boing grow shrink thud ding magic sad crowd rumble splash alarm phone zap cash step gasp door. **fx**: confetti rain flash lines
