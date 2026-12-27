# AI Coworker

AI Coworker is a ready-to-use team of 23 AI specialists that helps you go from a rough idea to clean, tested, well-designed software. You tell it what you want to build, answer a few quick questions about look and feel, and let it handle planning, design, layout, code, writing, security checks, and testing in order.

You do not need to be a developer or learn prompt engineering to use it.

---

## Quick start (3 steps)

1. **Download it and add it to your project.** Open a terminal and run these, with the path to your own project folder (new or existing, but it must already exist):

   ```bash
   git clone https://github.com/AlgorithSage/AI_COWORKER.git
   cd AI_COWORKER
   python tools/install.py "path/to/your-project"
   ```

   It puts everything in one `AI_COWORKER` folder, keeps your own files as they are, and hides itself from git. No git? On the GitHub page, choose **Code**, then **Download ZIP**, unzip it, and run the last line inside that folder.
2. **Open your project** in your AI coding tool (Claude Code, Cursor, Antigravity, Gemini CLI, Copilot). If the tool does not pick it up by itself, tell it: `Read AI_COWORKER/Master_prompt.md`.
3. **Type:** `initialize`

**No Python?** Copy this folder into your project, name it `AI_COWORKER`, and add these two lines to your project's `.gitignore`: `AI_COWORKER/` and `shared_memory/`. Then tell your tool to read `AI_COWORKER/Master_prompt.md`.

**Using a chat app that can't open folders** (ChatGPT, Gemini, Claude chat)? Attach [dist/AI_COWORKER_FULL.md](dist/AI_COWORKER_FULL.md) and type `initialize`.

> **Caution: never commit AI Coworker to your project's git repo.** It is a private tool, and `shared_memory/` can hold client details. The installer adds it to `.gitignore`, and the agents check before every commit. To check yourself, run this in your project: `python AI_COWORKER/tools/install.py . --check`

That is it. The AI will reply with a ready banner and ask you 7 short questions about your project, colors, theme, fonts, and layout. Answer what you care about, skip anything you do not, or just reply:

> `use sensible defaults`

And it will handle the rest.

---

## What happens next (how the AI works for you)

You do not have to run every step yourself. Here is the order the AI follows:

1. **Your design preferences (`client_design.md`)**
   Before designing anything, the AI asks about your colors, light/dark theme, style, fonts, and content. That way the result matches your taste instead of looking generic.

2. **Planning (`@PM`, `@GUARD`, `@ARCH`, `@STRUCTURE`)**
   Turns your idea into a clear list of features, checks for obvious risks before any code is written, plans how the app and database fit together, and designs the cleanest folder structure (`@STRUCTURE`) so every file has a clear home.

3. **Look and feel (`@REFERENCE`, `@DESIGN`, `@ADAPTIVE`, `@TYPO`, `@ASSETS`)**
   Share links to websites you like and `@REFERENCE` visits them, works out what they have in common, and suggests a mix that fits your project without copying anyone. The team then
   picks a style that fits your audience, builds a matching color palette with readable contrast, and chooses fresh, free fonts (so your site does not look like every other AI template). It also keeps track of past choices so new pages and projects feel different while staying true to your brand. Then `@ASSETS` sends you one short list of the photos, videos, logo or icons that would improve your site. Send what you have, or reply "skip" or "find free ones".

4. **Building (`@SPATIAL` -> `@VISUAL` -> `@MOTION` -> `@FE`, plus `@BE`)**
   - `@SPATIAL` plans spacing, alignment, and mobile layout *before* writing CSS so nothing looks cramped or overlaps.
   - `@VISUAL` sets what users notice first, button priority, colors, and shadows.
   - `@MOTION` adds smooth, accessible animations (only when useful).
   - `@FE` and `@BE` write the actual frontend and backend code.

5. **Quality checks (`@SEC`, `@ETHICS`, `@QA`, `@TESTER`)**
   Checks for security holes, privacy/compliance issues, and broken features. `@TESTER` tests every page, every HTTP/HTTPS connection, unit/integration/black-box/boundary (BVA) cases, Selenium and Jenkins CI pipelines, plus load, accessibility, and cross-browser checks. If something fails, it gets fixed and tested again.

6. **Launch and upkeep (`@OPS`, `@DATA`, `@DEBUGGER`, `@REPAIR`, `@COPY`)**
   Handles deployment and tracking, investigates bugs when they show up, fixes syntax/type errors cleanly, and edits text (`@COPY`) so headlines, buttons, emails, and docs sound like a real person wrote them.

---

## Handy commands you can type anytime

| What you want | Type this |
| :--- | :--- |
| Start a new project from scratch | `initialize` |
| Skip the design questions | `use sensible defaults` |
| Plan features from an idea | `Act as @PM. Here is my idea: ...` |
| Plan or review project folders & file placement | `Act as @STRUCTURE` |
| Use websites you like as inspiration | `Act as @REFERENCE. I like: (paste links)` |
| Pick a fresh style and colors | `Act as @ADAPTIVE` |
| Pick new, non-generic fonts | `Act as @TYPO` |
| Find out which photos, videos or icons your site needs | `Act as @ASSETS` |
| Fix cramped spacing or broken layout | `Act as @SPATIAL` |
| Add smooth animations | `Act as @MOTION` |
| Check security, privacy, and bugs | `Run all gates` |
| Run full E2E, HTTP/HTTPS, BVA, Selenium & Jenkins tests | `Act as @TESTER` |
| Fix a bug or find why something broke | `Act as @DEBUGGER` |
| Fix build, lint, or TypeScript errors | `Act as @REPAIR` |
| Rewrite stiff or AI-sounding text | `Act as @COPY` |

---

## Optional: better animations in real code projects

When you are working inside an actual app folder, you can install Motion's free AI helper so `@MOTION` gets live documentation:

```bash
npm install motion
npx motion-ai
```

*(If you pay for Motion+, you can run `npx motion-ai --plus` for extra tools like performance scoring and spring generators.)*

---

## Optional: let the AI look at pages

`@REFERENCE` visits websites you like, and `@SPATIAL` checks spacing on finished pages. Both need Python and one install:

```bash
pip install playwright
```

They use Chrome or Edge if you have it. If not, also run `python -m playwright install chromium`.

---

## Folder map (only if you want to look inside)

| File / Folder | What it is for |
| :--- | :--- |
| [Master_prompt.md](Master_prompt.md) | The main prompt you paste to start a session. |
| [client_design.md](client_design.md) | The full list of optional design questions (colors, theme, fonts, layout). |
| [Shared_memory_structure.md](Shared_memory_structure.md) | Shared notes format so agents stay in sync across long projects. |
| [agents/](agents/) | All 23 agent instructions, grouped into 6 short files. |
| [project-structure-architect/](project-structure-architect/) | Plans project folder structures and import rules (`@STRUCTURE`). |
| [reasoning-about-layout/](reasoning-about-layout/) | Spacing, alignment, mobile layout rules, and a Playwright layout checker. |
| [visual-design-system/](visual-design-system/) | Visual hierarchy rules, color/shadow tokens, and an 8-point visual check. |
| [reference-blender/](reference-blender/) | Visits websites you like, measures their design and blends the best parts (`@REFERENCE`). |
| [asset-manager/](asset-manager/) | Asks for photos, videos, logos and icons, and checks you are allowed to use them (`@ASSETS`). |
| [motion-expert/](motion-expert/) | Animation rules and `npx motion-ai` setup guide. |
| [rapid-randomizer/](rapid-randomizer/) | Keeps new projects, pages, and sections from looking the same. |
| [shared_memory/](shared_memory/) | Blank templates for plans, reports, and design history. The installer adds them to your project. |
| [dist/AI_COWORKER_FULL.md](dist/AI_COWORKER_FULL.md) | Everything in one file, for chat apps that cannot open folders. |
| [CLAUDE.md](CLAUDE.md), [AGENTS.md](AGENTS.md) | Load the system by itself in Claude Code and other coding tools. |
| [tools/install.py](tools/install.py) | Adds AI Coworker to a project and keeps it out of git. |
| [tools/build.py](tools/build.py) | For maintainers: run it after editing any prompt file. It rebuilds the generated files and checks for mistakes. |
| [GSD/](GSD/) | Optional step-by-step planning and verification toolkit for bigger builds. |

---

## Tips for the best results

- **For small projects:** Stay in one chat.
- **For bigger projects:** Do planning in one chat, then start a fresh chat for each feature so the AI stays sharp. Your plans are saved in `shared_memory/`, so nothing gets lost between chats.
- **No need to memorize agent names:** Describe what you need in plain English. Agents also step in by themselves when they spot something to improve, and they ask before doing anything big.
