Source: https://github.com/lackeyjb/playwright-skill (MIT), commit dd47a6a, skills/playwright-skill.
Checked 21 Dec: run.js + lib/helpers.js only spawn node with your script and probe localhost ports. No telemetry or outside calls.
Setup here: node_modules/playwright is a link to the pre-installed /opt/node-tools Playwright (do NOT run `npm run setup` in the cloud).
On a Mac: run `npm run setup` once in this folder. Run headless with PW_HEADLESS=true.
