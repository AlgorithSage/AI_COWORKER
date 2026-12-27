<div align="center">

# AI Coworker

**Turn your idea into a well-designed, tested website or app.**

A team of 23 AI specialists that plans, designs, builds and checks your project.<br>
You describe what you want in plain words. No coding knowledge needed.

[Get started](#get-started) &nbsp;•&nbsp; [How it works](#how-it-works) &nbsp;•&nbsp; [What to type](#what-to-type) &nbsp;•&nbsp; [Help](#help)

</div>

---

## Get started

**You need:** an AI coding tool (such as Claude Code, Cursor, Antigravity, Gemini CLI or Copilot) and [Python](https://www.python.org/downloads/).

### 1. Download

Click the green **Code** button at the top of this page, choose **Download ZIP**, and unzip it.

### 2. Add it to your project

Create a folder for your project, or use one you already have. Then open a terminal in the unzipped folder and run:

```bash
python tools/install.py "path/to/your-project"
```

Your own files stay as they are.

### 3. Start

Open your project folder in your AI tool and type:

```text
initialize
```

The AI asks 7 short questions about what you want. Answer the ones you care about, or reply `use sensible defaults`.

> [!TIP]
> **Prefer a chat app like ChatGPT, Gemini or Claude?** Skip the steps above. Open [this file](dist/AI_COWORKER_FULL.md), click the download icon at its top right, attach it to a new chat and type `initialize`.

---

## How it works

| Step | What happens | What you do |
| :--- | :--- | :--- |
| **1.&nbsp;Ask** | Learns your goal, colors, style and favorite websites | Answer a few questions |
| **2.&nbsp;Plan** | Turns your idea into a clear list of features | Check that it matches your idea |
| **3.&nbsp;Design** | Chooses colors, fonts and layout, and lists the photos or videos that would help | Approve the look and send what you have |
| **4.&nbsp;Build** | Creates the pages and everything behind them | Look at the result and ask for changes |
| **5.&nbsp;Check** | Tests security, privacy, every page and phone screens | Nothing, unless it needs a decision |
| **6.&nbsp;Launch** | Prepares your project to go live | Say yes when you are ready |

---

## What to type

You can always just describe what you need. These also work at any time:

| I want to... | Type |
| :--- | :--- |
| Start a project | `initialize` |
| Use websites I like as inspiration | `I like these sites: (paste links)` |
| Get new colors and a new style | `Act as @ADAPTIVE` |
| Try different fonts | `Act as @TYPO` |
| Know which photos or videos I need | `Act as @ASSETS` |
| Fix a page that looks cramped or messy | `Act as @SPATIAL` |
| Add smooth animations | `Act as @MOTION` |
| Make the text sound more natural | `Act as @COPY` |
| Fix something that is broken | `Act as @DEBUGGER` |
| Check everything before launch | `Run all gates` |

---

## Keep it private

> [!CAUTION]
> **Never commit AI Coworker to your project's git repo.** It is your private tool, and its notes can include client details.

The installer hides it from git for you, and the AI is told to check before every commit. To check it yourself, run this in your project folder:

```bash
python AI_COWORKER/tools/install.py . --check
```

---

## Help

<details>
<summary><b>I typed "initialize" and nothing special happened</b></summary>

<br>

Your tool did not load the instructions by itself. Type this, then try again:

```text
Read AI_COWORKER/Master_prompt.md
```

</details>

<details>
<summary><b>I don't have Python</b></summary>

<br>

1. Copy the unzipped folder into your project and name it `AI_COWORKER`.
2. Add these two lines to a file called `.gitignore` in your project folder:

   ```text
   AI_COWORKER/
   shared_memory/
   ```

3. Open your project in your AI tool and type `Read AI_COWORKER/Master_prompt.md`, then `initialize`.

</details>

<details>
<summary><b>Can I add it to a project I already started?</b></summary>

<br>

Yes. The installer keeps your existing files. If you already have a file it needs, such as `AGENTS.md`, it tells you which line to add.

</details>

<details>
<summary><b>How do I get better results?</b></summary>

<br>

- Share two or three websites you like, and say what you like about each.
- Send your real text, logo and photos early.
- For a big project, start a new chat for each feature. Your plans are saved in `shared_memory/`, so nothing gets lost.

</details>

<details>
<summary><b>Optional extras</b></summary>

<br>

**Let the AI look at web pages.** This lets it visit the sites you like and check the spacing on finished pages:

```bash
pip install playwright
```

It uses Chrome or Edge if you have one of them. If not, also run `python -m playwright install chromium`.

**Better animations.** Run this inside a JavaScript project:

```bash
npm install motion
npx motion-ai
```

</details>

---

## For developers

<details>
<summary><b>Meet the 23 agents</b></summary>

<br>

| Team | Agents |
| :--- | :--- |
| [Planning](agents/01_planning.md) | `@PM` `@GUARD` `@ARCH` `@STRUCTURE` |
| [Design](agents/02_design_suite.md) | `@DESIGN` `@REFERENCE` `@ADAPTIVE` `@TYPO` `@ASSETS` |
| [Building](agents/03_engineering.md) | `@SPATIAL` `@VISUAL` `@MOTION` `@FE` `@BE` |
| [Checking](agents/04_gates.md) | `@SEC` `@ETHICS` `@QA` `@TESTER` |
| [Launch and repair](agents/05_ops_and_repair.md) | `@OPS` `@DATA` `@DEBUGGER` `@REPAIR` |
| [Writing](agents/06_copy_and_edit.md) | `@COPY` |

</details>

<details>
<summary><b>What is in each folder</b></summary>

<br>

**Start here**

| File | Purpose |
| :--- | :--- |
| [Master_prompt.md](Master_prompt.md) | The main instructions and the order of work |
| [client_design.md](client_design.md) | The full list of design questions |
| [Shared_memory_structure.md](Shared_memory_structure.md) | The format agents use to share their work |

**Agents and skills**

| Folder | Purpose |
| :--- | :--- |
| [agents/](agents/) | Instructions for every agent |
| [project-structure-architect/](project-structure-architect/) | Folder planning |
| [reference-blender/](reference-blender/) | Learning from websites you like |
| [asset-manager/](asset-manager/) | Photos, videos, logos and permissions |
| [rapid-randomizer/](rapid-randomizer/) | Keeping each design different |
| [reasoning-about-layout/](reasoning-about-layout/) | Spacing, phone layouts and a layout checker |
| [visual-design-system/](visual-design-system/) | Colors, shadows and what stands out |
| [motion-expert/](motion-expert/) | Animation |

**Support**

| Folder | Purpose |
| :--- | :--- |
| [shared_memory/](shared_memory/) | Blank templates for plans and reports |
| [GSD/](GSD/) | Extra planning toolkit for bigger builds |
| [tools/](tools/) | The installer and the build script |
| [dist/](dist/) | Everything in one file, for chat apps |

</details>

<details>
<summary><b>Changing AI Coworker itself</b></summary>

<br>

After editing any prompt or skill, run `python tools/build.py`. It rebuilds the generated files and checks for broken links and mismatched agent lists. Do not edit `dist/` by hand.

</details>
