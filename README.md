# AI9app Media Agent: browser-agent skill

An agent skill that lets an AI agent use the [AI9app AI Media Agent](https://ai9app.io/ai-media-agent) page for you, by clicking the page's own buttons. It works with any agent that can control a web browser: Claude, ChatGPT, Gemini, Copilot, Perplexity, Manus, open-source browser agents, and your own. The agent can make AI images, videos, talking avatars, voice, dubbing, translations, AI dramas and consistent AI characters.

What the agent does:
- Uses the page's **manual** controls. It keeps the page's built-in *AI Agent Mode* off, because your agent is already the agent.
- Attaches references through the page's own tools (Upload, + Add image / video / audio, My Stuff) and names them in the prompt with `@Image1` / `@Video1` / `@Audio1`.
- Handles **AI dramas, multi-scene story videos and recurring AI characters**. It plans the story, characters and shots in text first, at no cost. Then it builds character and location images, generates matching clips, and keeps continuity between them.
- **Tells you the credit cost and waits for your OK before every generation.** For bigger projects you approve one numbered list with a credit ceiling. It never signs in for you, never buys credits and never confirms a high-cost dialog on its own.

## What's inside

```
ai9app-media-agent/                 ← the skill (open SKILL.md format)
  SKILL.md                          ← rules and main loop
  references/
    page-map.md                     ← layout, data-tour selectors, English + 繁體中文 labels
    workflows.md                    ← step-by-step recipes for every tool
    references-and-tags.md          ← attaching references, @ tags, / menus
    ai-drama-and-characters.md      ← AI drama / story video / consistent character: plan → assets → clips → assemble
    limits-and-troubleshooting.md
universal/AGENT-INSTRUCTIONS.md     ← the same rules in ~5,500 characters, for any agent's instructions box
AGENTS.md                           ← pointer for agents that read AGENTS.md when they open a repo
dist/ai9app-media-agent.zip         ← the skill folder zipped, for agents that upload skills
dist/ai9app-media-agent-full.md     ← everything in one file, for agents that take a single document
build.py                            ← rebuilds dist/ after you edit the skill
```

## Pick the format your agent supports

| Your agent supports… | Use |
|---|---|
| **Skills** (the `SKILL.md` format, as zip upload or skills folder) | `dist/ai9app-media-agent.zip`, or copy the `ai9app-media-agent/` folder into the agent's skills folder |
| **Instructions plus files** (custom instructions, projects, custom assistants, workspaces, knowledge files) | Paste `universal/AGENT-INSTRUCTIONS.md` as instructions, then attach the 5 files in `ai9app-media-agent/references/` |
| **One document only** (a system prompt, a single rules or context file) | `dist/ai9app-media-agent-full.md` |
| **Reading a repo** (coding agents and CLIs that open `AGENTS.md`) | Clone this repo and point the agent at it; `AGENTS.md` tells it where to start |

The agent also needs a way to control a browser: a built-in browser or agent mode, a browser extension, computer use, or a browser tool such as Playwright or browser-use.

## Install examples

**Claude.** In claude.ai or the desktop app: **Settings → Capabilities → Skills → Upload skill** → `dist/ai9app-media-agent.zip`. Then use it with Claude in Chrome or computer use.
In Claude Code: `cp -r ai9app-media-agent ~/.claude/skills/`

**ChatGPT.** If your plan supports Skills, upload the zip. Otherwise create a Project, paste `universal/AGENT-INSTRUCTIONS.md` into its instructions, and add the reference files. Then use agent mode or the Atlas browser.

**Gemini, Copilot, Perplexity and other assistants with custom instructions.** Paste `universal/AGENT-INSTRUCTIONS.md` into the custom-instructions field (for example a Gem, a custom agent or a Space). Attach the reference files, or `dist/ai9app-media-agent-full.md`, where files are allowed. Then run it in that product's browsing or agent mode.

**Open-source and self-built agents** (browser-use, Playwright MCP, Stagehand, your own loop). Load `dist/ai9app-media-agent-full.md` into the system prompt, or load `SKILL.md` and read the reference files on demand. The `data-tour` selectors in `page-map.md` give scripted agents stable targets.

Product names and menus change. If yours differs, find where it accepts standing instructions and files, and use the matching row of the table above.

## Using it
1. Sign in to [ai9app.io](https://ai9app.io) in the browser the agent will use. The agent will not sign in for you.
2. Ask in plain language. Name the tool if you know it ("use Reference mode with Seedance 2.5"), or let the agent suggest one.
3. Approve the cost when the agent asks. Results are saved to **My Stuff** on AI9app.

Example for a bigger project: *"Make a 45-second 9:16 AI short drama in Cantonese about a courier who finds a key. Same main character in every shot."* The agent first returns the story, characters, shot plan and budget for your approval, then produces it.

It works with the English and the 繁體中文 site. The agent reads labels in either language and also uses stable page selectors. It works even better alongside an `ai-drama-studio` skill, if you have one, for writing scripts. That skill isn't required.

## Updating
The AI9app page changes often. If a label or limit is out of date, the agent is told to trust the page. After editing files in `ai9app-media-agent/`, run `python build.py` to rebuild `dist/`. Pull requests with updated labels are welcome.

## Disclaimer
Each generation uses AI9app credits on your account. The agent asks before every one, but you are responsible for what you approve.
