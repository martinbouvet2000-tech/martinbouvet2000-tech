<img src="assets/header.svg" alt="Martin Bouvet: system status, with repositories, tests, CI, latest release, and the jobs that run every day" width="100%" />

<h3 align="center">I build AI systems that work while I don't.</h3>

<p align="center">
Business at emlyon · LLMs, generative and agentic AI at Oxford · one builder, a team of agents<br />
<a href="#systems">Systems</a> · <a href="#creative">Creative</a> · <a href="#products">Products</a> · <a href="#atlas">All 25 projects</a> · <a href="https://martinbouvet2000-tech.github.io/">Portfolio ↗</a>
</p>

I own the problem, the product decisions and the trade-offs; agents compress the distance between a decision and tested code. This page is ordered the way I rank my own work: **systems first, then creative work, then products**. Every number on it comes from a repository, a test run or a live URL, and most of the pictures are drawn by code from real data.

---

## Systems

<sub>Agents, pipelines and developer tooling: where most of my code lives.</sub>

<a href="https://github.com/martinbouvet2000-tech/nightshift"><img src="assets/covers/nightshift.svg" alt="01, nightshift: a second brain that works while you sleep. Open source, v0.3, 129 tests, CI on Linux, Windows and Docker, runs nightly at 00:30" width="100%" /></a>

**The problem.** I saved hundreds of videos and remembered almost none of them. Saving is not learning.  
**What I built.** A pipeline that turns saved videos, feeds and podcasts into scored Markdown notes, and a Claude Code agent that consolidates the vault overnight inside hard limits: a time window, a lock, a timeout, one retry, and a proof line it must print before the run counts as done. Its file access never leaves the vault, because a transcript from the internet is untrusted input.  
**Check it yourself.** 129 tests · CI on Linux, Windows and Docker · a demo that runs offline, with no API key, in under a minute · [v0.3.0](https://github.com/martinbouvet2000-tech/nightshift/releases/tag/v0.3.0) adds RSS, Atom and podcast feeds with the standard library only · [37 nights](https://github.com/martinbouvet2000-tech/nightshift/blob/main/docs/37-nights.md): what it cost to host this on a laptop.

<img src="assets/nightly.svg" alt="Terminal replay of the night agent's latest run: when it ran, notes read, links created, vault health, and the changes it proposed for review" width="100%" />

<sub>The agent's latest real run, redrawn from its own counters, never its contents. It is due at 00:30; when the laptop sleeps through it, it runs at the next wake-up and the title says so. <a href="https://github.com/martinbouvet2000-tech/nightshift">Repository</a> · <a href="https://martinbouvet2000-tech.github.io/work/ai-os.html">Case study</a> · <a href="scripts/build_nightly.py">the generator</a></sub>

### Founder OS: a company of agents on one laptop

<a href="https://martinbouvet2000-tech.github.io/ville/"><img src="assets/ville.svg" alt="Isometric map of the agent city: one building per AI agent on duty, lit windows where it worked that day, and the day's wake-ups, errors and hourly rhythm" width="100%" /></a>

44 agents report to a mission core. Every 15 minutes a scheduler wakes the ones that have mail or whose hour has come; I steer them from Telegram and watch them on a read-only console. One Node process on SQLite, 1,441 tests. The code stays private because it runs on my personal data, so what it does is published as counters only: one building per agent, a lit window for work done, a red one for an error, redrawn every night from its own database. <a href="https://martinbouvet2000-tech.github.io/ville/">Walk around the city</a> · <a href="scripts/collect_ville.py">the collector and its whitelist</a>

<a href="https://github.com/martinbouvet2000-tech/claude-code-stage-4"><img src="assets/covers/claude-code-stage-4.svg" alt="02, Claude Code Stage 4: gates an AI agent cannot talk its way past. Open source, 14 practices, enforced by hooks and CI" width="100%" /></a>

**The problem.** An agent writes code faster than anyone can review it, and asking it nicely to run the tests is not a process.  
**What I built.** Two skills in the skills.sh layout. `web-stage-4` is a 14-practice standard that bootstraps a Next.js repo carrying its own gates: a hook that blocks the agent from reading secrets, a hook that refuses to stop on a type error or a red test, and blocking CI with Playwright, axe and Lighthouse budgets. `skill-router` keeps a registry of every installed skill, with a drift guard that fails when the registry and the disk disagree. Zero-dependency Node scripts, tested on Windows.

```bash
npx skills add martinbouvet2000-tech/claude-code-stage-4
```

<sub>Also in this lane, in the <a href="#atlas">atlas</a>: <b>percept</b>, an MCP server that gives Claude eyes and ears on video (116 tests, 11 of 11 impacts located within 30 ms) · the <b>saves pipeline</b> that feeds nightshift twice a day · <a href="https://github.com/martinbouvet2000-tech/business-idea-radar">Business Idea Radar</a> · an offline <b>local AI lab</b> on open-weight models.</sub>

---

## Creative

<sub>Design systems, data-driven visuals, motion and interfaces.</sub>

<a href="https://martinbouvet2000-tech.github.io/podium/"><img src="assets/covers/podium.svg" alt="03, Podium: every 2026 fashion week, indexed. Live and open source, 1,103 shows, 587 houses, 18 seasons" width="100%" /></a>

**What it is.** An index of the 2026 fashion weeks, from Paris couture to Copenhagen and Mexico City: houses, designers, cities, looks and models.  
**How it works.** A Node scraper collects Vogue Runway season by season into a cache, a build step writes one JSON file, and a static site renders 1,103 shows from it. Only a short excerpt of each review is published, with its author and a link back. A personal project, unaffiliated with Condé Nast.  
[Live site](https://martinbouvet2000-tech.github.io/podium/) · [Repository](https://github.com/martinbouvet2000-tech/podium)

**The design lab.** Most of my creative work sits close to the agents:

- **Creative Intelligence Engine**: a creative department for agents. Art directions, techniques and references live in one knowledge base, and every piece goes through a create, critique, fix loop; next, a blind benchmark has to show the loop actually improves the work.
- **ATHÉNA**: a brand and design system with a Greek-myth identity, 13 components, two themes, a 15-slide charter and a 6-second animated intro rendered in code with Remotion, in three formats.
- **Talos and Vault Desktop**: my second brain as a local web cockpit designed in Claude Design, with the vault drawn as a living planet at its centre, at 0.66 ms per frame.
- **Motion Kit**: a motion library in two files and no dependencies; effects are switched on with HTML attributes.

**This page.** Every picture on it is generated: the header from the GitHub API each morning, the terminal from the night agent's counters, the city from Founder OS's database, and the covers and the atlas from [one JSON file](assets/projects.json). Python standard library only, with tests that fail when a picture drifts from its data.

---

## Products

<sub>Apps people can open today.</sub>

<a href="https://cachet-facture.vercel.app"><img src="assets/covers/cachet.svg" alt="04, Cachet: e-invoicing compliance for very small businesses. Live, 150 unit and 49 end-to-end tests, Lighthouse 100 on accessibility and SEO, private code" width="100%" /></a>

**The problem.** Every French business must now be able to receive e-invoices, and from 1 September 2027 the smallest ones must issue them too. Most have no idea where they stand.  
**What I built.** A readiness diagnostic, guides, booking for an on-site audit, and an invoice checker that runs entirely in the browser: 18 checks on the PDF, SIREN, SIRET and VAT numbers validated by their checksums, and 12 checks on the embedded Factur-X XML. Nothing leaves the user's machine.  
**Check it yourself.** 150 unit and 49 end-to-end tests · Lighthouse 100 on accessibility, best practices and SEO · the code is private. [Live site](https://cachet-facture.vercel.app)

<a href="https://github.com/martinbouvet2000-tech/nous-deux"><img src="assets/covers/nous-deux.svg" alt="05, Nous Deux: warm product, paranoid backend. Live, 430 tests, 24 migrations, sign-ups capped at two" width="100%" /></a>

**The problem.** Two people living apart juggle time zones, two timetables and a dozen apps to share small daily moments, with data as private as data gets.  
**What I built.** One shared space: dual clocks, an opt-in live map with 48-hour retention, a calendar that imports a whole school timetable from a PDF, and time capsules the database keeps sealed until their date. Notifications say *who* did something, never *what*.  
**Check it yourself.** Security lives in row-level policies, not in the client: 24 migrations, sign-ups capped at two accounts, 430 test cases, CI on every push. [Repository](https://github.com/martinbouvet2000-tech/nous-deux) · [Live app](https://martinbouvet2000-tech.github.io/nous-deux/) · [Case study](https://martinbouvet2000-tech.github.io/work/nous-deux.html)

<sub>Also shipped: <a href="https://martinbouvet2000-tech.github.io/code-examen/">Code Examen</a>, an offline driving-test trainer with 458 questions · <a href="https://diabalise.vercel.app">DiaBalise</a>, a diabetes orientation assistant evaluated on 300 questions (97% safe answers) · <a href="https://martinbouvet2000-tech.github.io/Diabete/">Diavie</a> · <a href="https://cortex-revisions.vercel.app">Cortex</a>, paused, live in demo mode.</sub>

---

## Atlas

<img src="assets/atlas.svg" alt="Project atlas: every project of 2026 on one timeline, grouped into systems, creative and product lanes, with status, public source and one line of proof each" width="100%" />

<!-- index:start -->
<details>
<summary><b>The full index: 25 projects, with the proof and the links</b></summary>

#### Systems & agents
<sub>Agents, pipelines and developer tooling: where most of the code lives.</sub>

| | Project | What it is | Proof | Links |
|---|---|---|---|---|
| 🟠 | **nightshift** ◆ | A second brain that works while you sleep: saved videos and feeds become scored Markdown notes, then a Claude Code agent consolidates the vault overnight. | 129 tests · CI on Linux, Windows, Docker · v0.3.0 | [Source](https://github.com/martinbouvet2000-tech/nightshift) · [Case study](https://martinbouvet2000-tech.github.io/work/ai-os.html) |
| 🟠 | **Founder OS** | A small company of AI agents on one laptop: a mission core, a scheduler that wakes agents every 15 minutes, a Telegram relay and a read-only live console. | 44 agents · 1,441 tests · one Node process on SQLite | [Page](https://martinbouvet2000-tech.github.io/ville/) |
| 🟠 | **Claude Code Stage 4** ◆ | Two Claude Code skills: a 14-practice standard enforced by hooks and blocking CI an agent cannot skip, and a skill router with a drift guard. | 14 practices · hooks + blocking CI · tested on Windows | [Source](https://github.com/martinbouvet2000-tech/claude-code-stage-4) |
| ⚪ | **percept** | An MCP server that gives Claude eyes and ears on video: it follows transitions, hears impacts and separates the soundtrack. | 116 tests · 11/11 impacts within 30 ms · 12/12 fades | <sub>private</sub> |
| 🟠 | **Saves pipeline** | Turns saved Instagram, YouTube and TikTok videos into knowledge notes twice a day: transcription, vision, scoring, entity notes. The open core is nightshift. | 16 steps · 351 videos transcribed · runs at 9:00 and 21:00 | <sub>private</sub> |
| ⚫ | **Business Idea Radar** ◆ | Scans Reddit for recurring, costly problems, pre-scores threads before any token is spent, then has Claude rank them into tiered opportunities. | 60 tests · CI · runs without API keys | [Source](https://github.com/martinbouvet2000-tech/business-idea-radar) · [Page](https://martinbouvet2000-tech.github.io/business-idea-radar/) |
| ⚪ | **Local AI lab** | An offline agent stack around swappable open-weight models: orchestrator, memory, permissions, and a router that decides how hard to think. | router 10/11 on unseen tasks · 17 tasks for 2.4 Wh | <sub>private</sub> |
| ⚫ | **HAO** | Hierarchical agent orchestration across model providers, with a live dashboard streamed over SSE. | 14/14 tests · 7 tools | [Case study](https://martinbouvet2000-tech.github.io/work/hao.html) |

#### Creative & design
<sub>Design systems, data-driven visuals, motion and interfaces.</sub>

| | Project | What it is | Proof | Links |
|---|---|---|---|---|
| 🟠 | **Podium** ◆ | An index of the 2026 fashion weeks: houses, designers, cities, looks and models, collected and rebuilt from Vogue Runway into a static site. | 1,103 shows · 587 houses · 18 seasons | [Source](https://github.com/martinbouvet2000-tech/podium) · [Live](https://martinbouvet2000-tech.github.io/podium/) |
| ⚪ | **Creative Intelligence Engine** | A creative department for agents: art directions, techniques and references in one knowledge base, and a create, critique, fix loop that a blind benchmark will have to validate. | first full loop shipped on Lab 01 | <sub>private</sub> |
| ⚫ | **ATHÉNA** | A brand and design system: a Greek-myth identity, 13 components, two themes, a 15-slide charter and a 6-second animated intro rendered in code. | 13 components · intro in 3 formats (Remotion) | <sub>private</sub> |
| ⚪ | **Talos** | My second brain drawn as a living planet, the home of its future assistant, inside Vault Desktop. | 0.66 ms per frame on average | <sub>private</sub> |
| ⚪ | **Vault Desktop** | A local web cockpit for the second brain, designed in Claude Design: briefs, ideas to sort, signals, alerts. | 4 audits: security, data, UX, code | <sub>private</sub> |
| 🟠 | **This profile** ◆ | The page you are reading: header, terminal, agent city and this atlas, drawn in Python from real data, never by hand. | stdlib only · tested · redrawn every morning | [Source](https://github.com/martinbouvet2000-tech/martinbouvet2000-tech) |
| 🟠 | **Portfolio site** ◆ | A hand-built portfolio with five case studies and a walkable map of my agent city, no framework. | 5 case studies · no framework | [Source](https://github.com/martinbouvet2000-tech/martinbouvet2000-tech.github.io) · [Live](https://martinbouvet2000-tech.github.io/) |
| ⚫ | **Aurélia** ◆ | A Shopify theme and landing page for an LED light-therapy mask brand. | Shopify theme + landing page | [Source](https://github.com/martinbouvet2000-tech/aurelia-masque) · [Live](https://martinbouvet2000-tech.github.io/aurelia-masque/) |
| ⚪ | **Motion Kit** | A motion library in two files and no dependencies: effects are switched on with HTML attributes. | 8 attributes · zero dependencies | <sub>private</sub> |
| ⚫ | **Design school for Claude** | Trains an agent's design judgement against my own ratings of reference sites. | agreement with my ratings 0.5 → 0.73 | <sub>private</sub> |

#### Products
<sub>Apps people can open today, and the ones on pause.</sub>

| | Project | What it is | Proof | Links |
|---|---|---|---|---|
| 🟠 | **Cachet** | E-invoicing compliance for French micro-businesses: a readiness diagnostic, a browser-only invoice checker with Factur-X checks, guides and booking. | 150 unit + 49 e2e tests · Lighthouse 100 accessibility and SEO | [Live](https://cachet-facture.vercel.app) |
| 🟠 | **Nous Deux** ◆ | A private installable app for a long-distance couple: dual clocks, an opt-in live map, a two-timezone calendar, time capsules sealed by the database. | 430 test cases · 24 migrations with row-level security | [Source](https://github.com/martinbouvet2000-tech/nous-deux) · [Live](https://martinbouvet2000-tech.github.io/nous-deux/) · [Case study](https://martinbouvet2000-tech.github.io/work/nous-deux.html) |
| ⚪ | **Cockpit** | My daily student cockpit in one self-contained HTML page: timetable, exams, spaced repetition, ideas and world news, refreshed by routines. | 173 versions · 221 tests | <sub>private</sub> |
| ✅ | **DiaBalise** | A diabetes orientation assistant grounded in French public health sources, my final project for the Le Wagon × emlyon generative-AI module. | 300-question eval: 97% safe · 2,353 simulated messages | [Live](https://diabalise.vercel.app) |
| ⚫ | **Cortex** | Course handout in, study system out: a study sheet, a quiz, spaced repetition and a tutor that answers only from that course. | security pass: lockout, rate limits, CSRF checks · live in demo mode | [Live](https://cortex-revisions.vercel.app) · [Case study](https://martinbouvet2000-tech.github.io/work/cortex.html) |
| ⚫ | **Diavie** ◆ | A French-first daily companion for people with diabetes: a content site and a food journal that works offline. | zero-dependency build · offline journal | [Source](https://github.com/martinbouvet2000-tech/Diabete) · [Live](https://martinbouvet2000-tech.github.io/Diabete/) · [Case study](https://martinbouvet2000-tech.github.io/work/diavie.html) |
| 🟠 | **Code Examen** ◆ | An offline PWA to revise the French driving-theory test, with an exam mode on the official 35/40 pass mark. | 458 questions · 10 series · works offline | [Source](https://github.com/martinbouvet2000-tech/code-examen) · [Live](https://martinbouvet2000-tech.github.io/code-examen/) |

<sub>🟠 live · ⚪ in progress · ✅ done · ⚫ paused · ◆ public source. Generated from <a href="assets/projects.json">assets/projects.json</a> by <a href="scripts/build_atlas.py">build_atlas.py</a>.</sub>

</details>
<!-- index:end -->

---

## How I work

```text
   me                          agents                        me
   ──                          ──────                        ──
   problem  ──►  spec  ──►  build  ──►  tests  ──►  review  ──►  ship
      ▲                                                            │
      └────── the night agent consolidates what I learned ◄────────┘
              (00:30, every day, inside hard limits)
```

I decide what the problem is, who it is for, what gets cut and what "done" means. Agents own execution speed. Every run ends with a verification pass and nothing ships on trust alone, which is why the readouts on this page are test counts, not adjectives. Five runs a day across four systems, each behind a lock, a timeout, one retry and a proof line, and a failure that writes itself into my journal instead of passing silently.

## Stack

**Build**: TypeScript · React · Next.js · Python · Node · SQLite  
**AI and agents**: Claude Code · Anthropic API · MCP · Whisper · llama.cpp  
**Design and motion**: Claude Design · Remotion · WebGL · generated SVG  
**Ship and run**: Supabase · PostgreSQL · Vercel · GitHub Actions · Docker · Stripe

## Now

**Cachet**: taking the checker to small businesses in Lyon, with on-site readiness audits.  
**nightshift**: PyPI, and real-run coverage for the night agent.  
**Creative Intelligence Engine**: its first blind benchmark, published whatever the result.

---

<sub>Nothing on this page is hand-written twice. The header is rebuilt every morning from the GitHub API by <a href="scripts/build_header.py">a script in this repo</a>, the terminal and the city are redrawn from their systems' own counters, and <a href="scripts/build_covers.py">the covers</a> and <a href="scripts/build_atlas.py">the atlas</a> come from <a href="assets/projects.json">projects.json</a>. If a number here is wrong, the fix is in the data, not in the prose.</sub>

**Contact**: [portfolio](https://martinbouvet2000-tech.github.io/) · [discussions](https://github.com/martinbouvet2000-tech/martinbouvet2000-tech/discussions) · [issues on nightshift](https://github.com/martinbouvet2000-tech/nightshift/issues)
