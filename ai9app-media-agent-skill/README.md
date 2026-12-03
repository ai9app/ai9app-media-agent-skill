# AI9app Media Agent: browser-agent skill

Lets a browser agent (Claude in Chrome, Claude's computer use, ChatGPT agent or Atlas) use the [AI9app AI Media Agent](https://ai9app.io/ai-media-agent) page for you. The agent can make AI images, videos, talking avatars, voice, dubbing and translations by clicking the page's own buttons.

<img width="1183" height="748" alt="image" src="https://github.com/user-attachments/assets/cc57190b-1e46-43b4-9d2c-3796daab05c0" />

What the agent does:
- Uses the page's **manual** controls. It keeps the page's built-in *AI Agent Mode* off, because your browser agent is already the agent.
- Attaches references through the page's own tools (Upload, + Add image / video / audio, My Stuff) and names them in the prompt with `@Image1` / `@Video1` / `@Audio1`.
- **Tells you the credit cost and waits for your OK before every generation.** It never signs in for you, never buys credits and never confirms a high-cost dialog on its own.

## What's inside

```
ai9app-media-agent/            ← the skill (upload this folder, or the zip)
  SKILL.md                     ← rules and main loop
  references/
    page-map.md                ← layout, data-tour selectors, English + 繁體中文 labels
    workflows.md               ← step-by-step recipes for every tool
    references-and-tags.md     ← attaching references, @ tags, / menus
    limits-and-troubleshooting.md
chatgpt/INSTRUCTIONS.md        ← the same rules shortened for ChatGPT
dist/ai9app-media-agent.zip    ← ready-to-upload skill zip
```

## Install

### Claude (claude.ai or the desktop app)
1. Download `dist/ai9app-media-agent.zip` from this repo.
2. Go to **Settings → Capabilities → Skills**, then **Upload skill**, and choose the zip.
3. Open a chat with Claude in Chrome (or computer use) and ask, for example: *"On AI9app, make a 10-second vertical video of my product from this image."*

### Claude Code
```bash
git clone https://github.com/<your-account>/<this-repo>.git
cp -r <this-repo>/ai9app-media-agent ~/.claude/skills/
```
Claude Code finds the skill automatically. Use it together with a browser tool such as Claude in Chrome.

### ChatGPT
- **If your ChatGPT plan supports Skills:** upload `dist/ai9app-media-agent.zip` the same way.
- **Otherwise:** create a **Project** (or a custom GPT). Paste `chatgpt/INSTRUCTIONS.md` into its instructions and upload the four files in `ai9app-media-agent/references/` as files or knowledge. Then use **agent mode** or the **Atlas** browser inside that project.

## Using it
1. Sign in to [ai9app.io](https://ai9app.io) in the browser the agent will use. The agent will not sign in for you.
2. Ask in plain language. Name the tool if you know it ("use Reference mode with Seedance 2.5"), or let the agent suggest one.
3. Approve the cost when the agent asks. Results are saved to **My Stuff** on AI9app.

Works with the English and the 繁體中文 site. The agent reads labels in either language and also uses stable page selectors.

## Updating
The AI9app page changes often. If a label or limit in these files is out of date, the agent is told to trust the page. Pull requests with updated labels are welcome.

## Disclaimer
Each generation uses AI9app credits on your account. The agent asks before every one, but you are responsible for what you approve.
