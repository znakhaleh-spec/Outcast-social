# Writing to Robot HQ

HQ page: https://claude.ai/artifact/DrN99yiX6u8bjUyCNRqz1x
Slug for every `claude-artifacts` db tool: `68122312-eb0e-4e3c-8d21-e51123c8a41b`

Load the tools with ToolSearch `select:mcp__claude-artifacts__db_get,mcp__claude-artifacts__db_write,mcp__claude-artifacts__db_list,mcp__claude-artifacts__upload_asset`.
If they are missing (normal in scheduled cloud runs), skip the HQ writes, put the same facts in the final message and `factory/reports/`, and keep working. HQ is a dashboard: never fail a run because of it. HQ always shows Buffer drafts for approval and each schedule's last-run status, with or without these writes.

## Rules
- All times are ISO strings (`new Date().toISOString()` style, UTC `Z`).
- An existing doc needs `ifVersion`: `db_get` it first and pass its `version`. New docs don't need it.
- Use unique ids for log, reports and runs: `<unix ms>-<robot>`, e.g. `1766243400000-researcher`.
- Send one `db_write` at a time. Batch up to 10 ops in one call.
- Keep it short. A log `msg` is one line. A report `body` is at most 15 lines.

## Collections
| Path | Who writes | Shape |
|---|---|---|
| `control/main` | the HQ buttons | `{campaign:'running'\|'stopped', paused:{<robotId>:true}, triggers:{cycle, analytics}}` (robots only read this) |
| `robots/<id>` | each robot | `{status:'working'\|'idle'\|'waiting'\|'error', task, role, skills:[], done:[], errors:[], tokens:{total, cost}, updatedAt}` |
| `log/<uid>` | everyone | `{at, robot, msg}` |
| `reports/<uid>` | researcher, creative, analytics, optimiser | `{robot, title, body, at}` |
| `queue/<reelId>` | creative → producer → social | `{at, stage, hook, format, caption, video, note, posts:[...]}` |
| `runs/<uid>` | optimiser | `{at, robot:'cycle'\|'analytics', total, cost, model}` |
| `analytics/latest` | analytics | `{updatedAt, formats:[{name, score, views}], totals:{views, sharesSaves}, insights:[], note}` |
| `analytics/etsy` | the user, from the HQ form | `{visits, orders, revenue, period, at, source}` |

Robot ids: `researcher`, `creative`, `producer`, `social`, `analytics`, `optimiser`.

`queue` stages, in order: `concept` → `scripted` → `rendered` → `awaiting_approval` → `scheduled` (set by the HQ Approve button) → `published` (set by analytics once Buffer says sent). Or `rejected`.

`queue.posts[]` items, one per channel, are filled by the Social Media Manager. The HQ Approve button sends exactly these:
`{service:'instagram'|'tiktok', channelId, draftId, text, assetId, metadata, dueAt}`

`queue.video` is the `/_blob/...` url that `upload_asset` returns for the mp4. Only the gallery uses it.

## Robot status updates
At the start of a step: `merge robots/<id> {status:'working', task:'<one line>', updatedAt}`.
At the end: `merge {status:'idle', task:'', updatedAt, done:[...last 10]}` (read the doc and append to `done` and `errors`, keeping the last 10).
On failure: `status:'error'` and add the exact error to `errors`.
