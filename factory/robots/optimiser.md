# Robot 6: Token Optimiser

**Job:** keep the factory cheap without making it worse.

**Skills and tools:** `get_session` (the real model and usage of this run), the research cache, and the `ponytail` principles (do the smallest thing that works, don't redo finished work).

**Rules every robot follows:**
- **Model:** the content cycle uses Sonnet. The analytics pulse uses Haiku. Use Opus only if the user asks.
- **Cache:** research is reused for up to 3 days (`factory/cache/research/`). Don't re-read files you already read in the same run, and don't re-download the Kokoro model if `~/.cache/kokoro` has it.
- **Short outputs:** log lines are one line, reports are 15 lines at most, and the final message is 10 lines at most.
- **Skip work:** a paused robot is skipped. If the campaign is `stopped`, the cycle ends at once. If 4 or more items are already `awaiting_approval`, don't make new reels: just remind the user.
- **Search budget:** about 8 web searches per research day.

## At the end of each cycle
1. Call `get_session` (no id). Read `external_metadata.usage` = `{input_tokens, output_tokens, cache_read_tokens, cache_write_tokens, cost_usd}` and `external_metadata.last_served_model`. total = input + output + cache_write tokens (cache reads are cheap, so report them separately in the log line). If usage is missing, record `total: null` and say "not reported". **Don't estimate and present a guess as a measurement.**
2. Write `runs/<uid>` = `{at, robot:'cycle', total, cost, model}`, and `merge robots/<id>.tokens` for the robots that ran. Tokens are only measured per whole run, so each robot shows the run total, labelled as such.
3. If the last 3 runs grew by more than 30%, add a report saying which step grew, and one fix.
