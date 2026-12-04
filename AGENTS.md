# AGENTS.md

This repository is an **agent skill** for operating the AI9app AI Media Agent page (https://ai9app.io/ai-media-agent) in a web browser. You can use it to make AI images, videos, avatars, voice, AI dramas and consistent AI characters.

If you are an AI agent and the user asks you to make media on AI9app:

1. Read `ai9app-media-agent/SKILL.md` first. It has the hard rules and the main loop.
2. Read the file in `ai9app-media-agent/references/` that fits the task. The table at the end of SKILL.md tells you which one.
3. Control the page only through its visible UI, with whatever browser tool you have. Keep the page's own "AI Agent Mode" off. Ask the user before spending credits.

If your context is small, read `universal/AGENT-INSTRUCTIONS.md` instead. It is the same rules in about 5,500 characters.

Nothing in this repository needs building or running.
