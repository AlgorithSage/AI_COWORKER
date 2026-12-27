# Client Design Intake (`client_design.md`)

> **Run this FIRST before `@DESIGN`, `@ADAPTIVE`, `@TYPO`, `@SPATIAL`, or `@VISUAL` start.**
> Ask the client these questions once, save their answers here (or in `shared_memory/design/CLIENT_DESIGN.md`), and pass them downstream.
> If the client skips a question or says "you decide," record the default and note it under **Assumptions**.

---

## 1. Project Basics
1. **What are we building?** *(e.g., landing page, pricing page, SaaS dashboard, settings form, mobile checkout)*
   - Answer:
2. **Who is the audience & what is the main job on this screen?**
   - Audience:
   - Main job (one sentence):
3. **What tech stack should we use?** *(e.g., React + Tailwind, HTML + CSS, Next.js)*
   - Answer:
4. **Layout density?**
   - [ ] Normal *(marketing, landing pages, forms, onboarding)*
   - [ ] Dense *(dashboards, data tables, admin tools)*

---

## 2. Theme & Visual Style *(feeds `@ADAPTIVE` & `@VISUAL`)*
5. **Color mode:**
   - [ ] Light
   - [ ] Dark
   - [ ] System / toggle (both)
6. **Overall personality (pick ONE):**
   - [ ] Serious, formal *(0–2px radius, deep neutral/blue, precise copy)*
   - [ ] Neutral, product *(4–8px radius, one confident primary, plain direct copy)*
   - [ ] Elegant, classic *(0–4px radius, gold/warm greys, calm polished copy)*
   - [ ] Playful, friendly *(12–24px radius, bright hue, warm casual copy)*
7. **Preferred aesthetic style (optional — pick 1 primary + 1 subtle accent):**
   - `Minimalism` | `Flat` | `Material` | `Skeuomorphism` | `Neumorphism` | `Glassmorphism` | `Claymorphism` | `Brutalism` | `Neobrutalism` | `Swiss / Editorial` | `Retro / Terminal`
   - Mode: [ ] Auto-blend (`auto_randomize_blend`)  [ ] Single style (`strict_single_style`)  [ ] My exact picks (`user_specified`)
   - Answer:
8. **Preferred macro layout (optional):**
   - [ ] Single column  [ ] Split screen  [ ] Card grid  [ ] Bento grid  [ ] Sidebar + content  [ ] Z-pattern  [ ] F-pattern  [ ] Let `@ADAPTIVE` pick
9. **Websites you like** *(paste up to 5 links or screenshots. `@REFERENCE` visits each one and suggests a mix that fits your project, without copying)*
   - Like (link, and what you like about it: colors, fonts, layout, animation, or the overall feel):
   - Avoid (link, and what puts you off):

---

## 3. Colors *(feeds `@ADAPTIVE` 60/30/10 engine & `@VISUAL` tokens)*
10. **Seed / brand colors (HEX, RGB, HSL, or plain words):**
    - Primary:
    - Secondary / Accent *(optional)*:
    - Background preference *(cool grey, warm grey, pure white, deep slate, etc.)*:
11. **Colors to strictly avoid:**
    - Answer:
12. **Do you already have a brand palette that must be kept exact?**
    - [ ] Yes *(auto-adjust lightness only if WCAG AA fails)*
    - [ ] No — give **2–3 colors** and `@ADAPTIVE` will auto-build a full **50–900 shade ladder for each** plus **two ready theme options**:
      - **Contrasty theme** (high-contrast separation, bold legibility)
      - **Tonal shades theme** (layered shades of the same colors across cards, borders, hovers, badges, and backgrounds for whole-page parity)

---

## 4. Typography & Fonts *(feeds `@TYPO`)*
13. **Typography vibe (pick ONE archetype, or let `@TYPO` roll):**
    - [ ] Luxury & Editorial *(high-contrast serif + clean neo-grotesque)*
    - [ ] Modern Tech & SaaS *(geometric sans + monospace accents)*
    - [ ] Swiss, Brutalist & Bold *(heavy industrial grotesque, tight tracking)*
    - [ ] Warm Humanist & Organic *(soft serif/sans, approachable feel)*
    - [ ] Avant-Garde & Retro-Futurism *(experimental, wide, or pixel-quirky)*
    - [ ] Surprise me with a fresh free pairing
14. **Specific fonts you already love or must use (optional):**
    - Display / Headings:
    - Body / UI:
    - Mono / Numbers / Badges:
15. **Any fonts to ban?** *(default banned: `Inter + Roboto`, `Montserrat + Open Sans`, `Poppins + Lato`, `Playfair Display + Source Sans Pro`)*
    - Answer:
16. **License requirement:**
    - [ ] 100% free for commercial use *(Google Fonts / Fontshare / Open Foundry / Velvetyne)*
    - [ ] Paid / custom license provided

---

## 5. Content & Assets *(prevents placeholders & rework)*
17. **Real copy / headings / fields / pricing data (paste if ready):**
    - Answer:
18. **Which of these do you have? (attach or link; `@ASSETS` will follow up with a short list made for your site)**
    - [ ] Logo  [ ] Product or place photos  [ ] Team photos  [ ] Videos  [ ] App screenshots  [ ] Icons or illustrations  [ ] Animations or 3D
    - For anything missing: [ ] Find free ones for me to choose from  [ ] Design without them  [ ] I will send them later
    - Did you make, buy, or get permission for these files? Have the people shown agreed to be on the site?
    - *(AI: mark empty slots clearly. No fake grey boxes, invented testimonials, logos, or stats.)*
19. **Any hard deadlines, accessibility needs, or brand rules?**
    - Answer:

---

## Handoff Mapping (For AI Agents)

| Answers | Passed To | Used For |
| :--- | :--- | :--- |
| Q1–Q4, Q17–Q19 | `@PM`, `@DESIGN`, `@SPATIAL` | Scope, density (`normal`/`dense`), real content, `S1–S7` CoS plan |
| Q9 | `@REFERENCE` → `@ADAPTIVE`, `@TYPO`, `@SPATIAL`, `@VISUAL`, `@MOTION` | Visited sites, shared traits, one owner per trait, `REFERENCE_BRIEF.md` |
| Q5–Q12 | `@ADAPTIVE` → `@VISUAL` | Personality, style blend, macro layout, 60/30/10 palette, `tokens.css` |
| Q13–Q16 | `@TYPO` → `@VISUAL` | Archetype, free font trio, CDN `<link>`, `--font-display`/`--font-body`/`--font-mono` |
| Q18 | `@ASSETS` → `@SPATIAL`, `@VISUAL` | Media list, permission checks, image shapes, `ASSET_MANIFEST.md` |

> **AI Rule:** Do NOT begin `@DESIGN`, `@ADAPTIVE`, `@TYPO`, `@SPATIAL`, `@VISUAL`, or `@FE` styling until the client answers this questionnaire (or explicitly says *"use sensible defaults"*).
