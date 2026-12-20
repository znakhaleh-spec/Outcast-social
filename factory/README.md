# OUTCAST AI Robot Factory

Six robots that research, write, make, prepare and measure OUTCAST reels every day, plus a 3D HQ where you watch them. **Auto-approve is on** (since 20 Dec 2026): finished reels are scheduled without asking.

**HQ (open this):** https://claude.ai/artifact/DrN99yiX6u8bjUyCNRqz1x

## How it runs
- **Content cycle**, a daily Claude Code routine on Sonnet: Analytics → Researcher → Creative → Producer → Social → Optimiser. The instructions are in `cycle.md`, plus one file per robot in `robots/`.
- **Analytics pulse**, a second cheap daily routine on Haiku, so the numbers stay fresh.
- **HQ buttons:** Start campaign turns both routines on and runs a cycle now. Stop turns them off. Pause skips one robot. Run now runs one robot. Approve schedules a reel in Buffer.
- **What HQ shows from cloud runs:** the Buffer calendar (every scheduled post), and each schedule's on/off and last-run result. Scheduled cloud runs can't write to the HQ database (tested), so their robot reports go in the run's notification and in `factory/reports/`. When you run a robot from a Claude chat, it updates the 3D robots, the gallery and the reports live (`HQ.md`).

## The six robots
| Robot | What it really does | Skills and tools |
|---|---|---|
| Viral Researcher | Searches the web for what's working in streetwear video, caches it for 3 days, writes the daily report | ig-viral, WebSearch, competitor-research |
| Creative Director | Writes 2 reel plans a day: hook, scenes, voiceover, caption, CTA, hashtags | ig-reel, ad-creative, short-form-video, ig-caption, ig-human |
| Video Producer | Renders the 9:16 MP4 with a free AI voice, subtitles and an original beat, then checks it by eye | reel-kit, voice_reel.py (Kokoro), ffmpeg, outcast-motion-graphics |
| Social Media Manager | Schedules every reel in Buffer automatically from `schedule.json`, 4 a day, never more than Buffer's free limit of 10 per channel | Buffer, publish-reels, content-calendar, Metricool |
| Analytics Manager | Reads views, shares, saves and watch time, ranks the formats, feeds the insights back | Buffer metrics, Metricool, ig-audit, etsy-seo |
| Token Optimiser | Picks the cheapest model per job, enforces caching and short output, records real usage per run | get_session, ponytail rules |

## What can't be automated for free, and the closest free option
| Wanted | Why not | What we do instead |
|---|---|---|
| Browse Instagram and TikTok for viral reels from the cloud | Both block bots and need a login, and scraping breaks their rules | Web search in the cloud, plus `ig-viral` in your own Chrome (Claude in Chrome) when you're at your Mac |
| Etsy visits and sales automatically | Etsy's API needs a developer app and a review; the website blocks bots | You type 4 numbers into the HQ Performance tab once a week |
| Facebook and Pinterest posting | Not connected in Buffer, and the free plan allows 3 channels | Pinterest through Metricool (already connected) after approval; connect Facebook in Buffer if you want it |
| Your cloned voice | Needs your recorded voice sample and your consent | Free Kokoro stock voices now; a cloned voice later if you send a sample |
| Exact tokens per robot | Usage is only reported per whole run | HQ shows real per-run totals and marks anything not reported |
| Updating Etsy listings | You said no changes without permission | The analytics robot suggests changes; you make them |

## Paid things it will never turn on by itself
Buffer or Metricool upgrades, ads, paid APIs, paid voice or video services. It asks first.

## Setup on a fresh machine
`bash factory/tools/setup.sh`: free Python packages plus the Kokoro voice model (Apache-2.0, about 350 MB, from GitHub).
