# rp-why: Three Dimensions of AI Collaboration

> **> Goose Skill** - Measures DOK (cognitive complexity), TM (tool maturity), and ADT (agentic delegation trust) to reveal growth in human-AI collaboration practice.

A self-reflection framework that tracks three dimensions of your AI collaboration over time. See where you are, where you've been, and where the practice is heading.

## Installation

```bash
bpm init            # once per project, if there's no bpm-lock.json yet
bpm install rp-why
```

rp-why is published on the [bpm](https://github.com/dakotafabro/bpm) registry from this repo.

Make sure you have the built-in skills extension enabled in Goose.

## Quick Start

```
/rp-why init       # Generate baseline from history
/rp-why baseline   # Same as init
/rp-why current    # Analyze current session
/rp-why compare    # Compare session to baseline
/rp-why overall    # Full longitudinal analysis
```

**First time?** Start with `/rp-why init` to establish your baseline, then use `/rp-why current` at the end of sessions to track your practice.

## What It Measures

| Dimension | What | Scale |
|-----------|------|-------|
| **DOK** (Depth of Knowledge) | Cognitive complexity of your prompts | 1.0 - 4.0 |
| **TM** (Tool Maturity) | Intentional orchestration of AI tools | Tier 1-6 (Orchestra Model) |
| **ADT** (Agentic Delegation Trust) | Health of the collaboration practice | 7 diagnostic zones |

### Key Metrics in Every Report

- **DOK 3+4 %** - Proportion of strategic/extended thinking. The primary growth signal.
- **Compression %** - Short directives carrying complex intent. Trust made visible in data.
- **Floor** - Lowest DOK on routine days. When this rises, the baseline becomes unreproducible.
- **Adjusted DOK** - Accounts for compression of intent (short prompts that carry complex meaning due to established context).

## The Seven Diagnostic Zones

The TM x DOK matrix produces zones that diagnose where your collaboration practice sits:

| Zone | What It Means | Action |
|------|---------------|--------|
| **Frontier** | TM and DOK matched and growing. Operating at the productive edge. | Document and share |
| **Growing** | Approaching a match. Building toward effective use. | Keep pushing DOK 3+ work |
| **Leveraging** | Strategic thinking encoded in the system (recipes, workflows, conventions). Prompt-level DOK looks low because the complexity lives in the configuration. | Protect this mode for execution weeks |
| **Expected** | Appropriate match for current level. Healthy starting position. | Ask "why" before implementing |
| **Thinking Ahead** | Cognitive depth exceeds tools. Opportunity to adopt more powerful orchestration. | Explore sub-agents, multi-step delegation |
| **Underutilizing** | Tools exceed cognitive depth. Opportunity to deepen the questions. | Batch simple queries, ask bigger questions |
| **Overpowered** | Significant mismatch. Resources spent without proportional return. | Redirect toward problems requiring analysis |

## Orchestra Model (TM Tiers)

| Tier | Name | Description |
|------|------|-------------|
| 1 | Solo | Human works alone. AI reviews after. |
| 2 | Duet | Back-and-forth conversation. Human prompts, AI responds, human edits. |
| 3 | Ensemble | Human provides meaningful body of work. Evaluates holistically. |
| 4 | Chamber | Human delegates work streams. Sub-agents introduced. Orchestration required. |
| 5 | Symphony | Multiple AI interactions coordinated toward unified goal. Minimal intervention. |
| 6 | Virtuoso | Flow state. Human and AI synthesized. Optimal DOK, ADT, and TM. |

## Commands

### `/rp-why init` (alias: `/rp-why baseline`)

Establishes your starting point by analyzing all available session history.

**What you get:**
- Three Dimensions snapshot (DOK, TM tier, ADT zone)
- DOK distribution with bar chart
- DOK 3+4 % and Compression %
- Growth targets for the next level
- Baseline saved for future comparisons

### `/rp-why current`

Analyzes the active session. The quick-check mirror at the end of a work block.

**What you get:**
- Session snapshot with Three Dimensions
- DOK distribution for this session
- Peak moment (highest-DOK prompt highlighted)
- Contextual growth nudge based on your diagnostic zone
- Reflection question

### `/rp-why compare`

Delta report showing movement from your baseline to now.

**What you get:**
- Side-by-side Three Dimensions comparison with deltas
- DOK distribution shift (percentage point changes)
- Trajectory direction (improving / stable / declining)
- "What Shifted" narrative interpreting the changes

### `/rp-why overall`

Full longitudinal report. The complete growth picture across all sessions.

**What you get:**
- Current standings with all metrics
- Rolling average (first 10 vs. last 10 sessions)
- Phase analysis (auto-detected trajectory shifts)
- Peak DOK and floor tracking
- Full dataset DOK distribution
- Growth story narrative

## Example Output

```
==================================================================
                    rp-why . CURRENT SESSION
==================================================================

SESSION SNAPSHOT
------------------------------------------------------------------
Date:             Jun 18, 2026
Prompts:          31 classified

THREE DIMENSIONS
------------------------------------------------------------------
DOK (Adjusted)       2.45
TM  (Tool Maturity)  Tier 5 . Symphony
ADT (Delegation)     Frontier

DIAGNOSTIC ZONE: Frontier
------------------------------------------------------------------
TM and DOK matched and growing together. Operating at the
productive edge.

DOK DISTRIBUTION
------------------------------------------------------------------
DOK 1 (Recall      ):  #-------------------   6.5%
DOK 2 (Application ):  ##########----------  48.4%
DOK 3 (Strategic   ):  #######-------------  35.5%
DOK 4 (Extended    ):  ##------------------   9.7%

DOK 3+4:  45.2%     Compression:  12.9%

PEAK MOMENT
------------------------------------------------------------------
"Design the report format alignment between try-rpwhy and the..."
  DOK 3 . Strategic Thinking

GROWTH NUDGE
------------------------------------------------------------------
Strong session. The collaboration is matched and productive.
Consider extending one thread into a multi-session investigation.

  What complex challenge could benefit from sustained
   exploration across your next few sessions?
```

## Requirements

- [Goose](https://github.com/aaif-goose/goose) AI agent
- Python 3.9+
- Goose sessions stored in the default session directory:
  - **macOS/Linux**: `~/.local/share/goose/sessions/`
  - **Windows**: `%LOCALAPPDATA%\goose\sessions\`

### Reading more than one session database

Goose can keep sessions in more than one place, for example when a tool runs goose with its own data root. Set `RPWHY_SESSIONS_DBS` to a list of goose `sessions.db` paths, separated like `PATH` (`:` on macOS and Linux, `;` on Windows), and rp-why analyzes them together:

```bash
RPWHY_SESSIONS_DBS="$HOME/.local/share/goose/sessions/sessions.db:/path/to/other/data/sessions/sessions.db"
```

With more than one path, rp-why opens each database read-only and copies its sessions and messages into one in-memory database, so analysis uses more memory than with one database. Session IDs from the second database on get a numeric prefix (`1:20261215_1`), so sessions from different databases never collide. Missing paths are skipped. With the variable unset or empty, rp-why reads the default database above.

## Tests

```bash
python3 -m unittest discover -s tests
```

The tests pin the diagnostic zone and Orchestra tier rules in `scripts/rp_why_core.py` and how `scripts/rp_why_sessions.py` reads one or several session databases.

## Upgrading from v3

If you have an existing baseline from the Gas Town x DOK era (v3), it will be read and translated automatically:

- Gas Town stages map to Orchestra Tiers
- Quadrant names map to diagnostic zones
- "Learning Zone" becomes "Expected"
- Existing DOK scores are preserved as-is

No action needed. Run `/rp-why init` to generate a fresh v4 baseline, or let the skill auto-migrate your existing one.

## How It Works

1. **Reads your Goose session database** (SQLite, stored locally)
2. **Classifies each prompt** by DOK level using keyword pattern matching
3. **Detects compression** (short prompts in established context that carry complex intent)
4. **Calculates adjusted DOK** (+1 level for compressed prompts, capped at 4)
5. **Estimates TM tier** from session characteristics (tool usage, sub-agents, delegation patterns)
6. **Derives ADT zone** from the TM x DOK matrix
7. **Generates reports** with contextual nudges based on your diagnostic zone

All data stays local. Nothing is sent externally.

## Custom Implicit Commands

The Configuration Effectiveness report (`/rp-why ce`) reads the Implicit Commands table in your AGENTS.md and scores whether the agent acted on each trigger phrase. A small set of general defaults ships with the skill: `proceed`, `status?`, `deploy`, `sync`, `start the dev server`, `check comments` and `monitor ci`. Any trigger without a fingerprint still gets counted, with a neutral score.

To score your own phrases, point `RP_WHY_IMPLICIT_COMMANDS` at a JSON file. A plain mapping extends the defaults:

```json
{
  "refresh the app": {
    "positive_signals": ["install", "launch"],
    "negative_signals": ["would you like"]
  }
}
```

To replace the defaults instead, wrap the mapping:

```json
{
  "mode": "replace",
  "commands": {
    "ship it": {"positive_signals": ["git push"], "negative_signals": []}
  }
}
```

Signals are regular expressions matched against the agent's lowercased reply and tool calls. `tool_call_present` and `no_question_in_response` are special positive signals. If the file can't be read or parsed, the defaults are used and a warning goes to stderr.

## Learn More

See [SKILL.md](./SKILL.md) for full documentation, including:
- Three Dimensions framework details
- Report format specifications
- Diagnostic zone matrix
- Growth nudge system
- Backward compatibility mapping
- Metrics reference

## Attribution

- **DOK Levels**: Norman Webb (1997). Criteria for alignment of expectations and assessments in mathematics and science education.
- **Orchestra Model (TM)**: Dakota Fabro (2026). Measuring Cognitive Complexity in Human-AI Collaboration.
- **Three Dimensions Framework**: Dakota Fabro (2026). rp-why longitudinal dataset.
- **Gas Town Stages** (v1-v3 foundation): Steve Yegge, "Welcome to Gas Town" (January 2026).

---

## Changelog

### v4.2.0 (December 2026)

**Several goose session databases.** Set `RPWHY_SESSIONS_DBS` to a list of goose `sessions.db` paths and rp-why analyzes them together, for example when a tool runs goose with its own data root. See [Reading more than one sessions database](#reading-more-than-one-session-database).

### v4.1.3 (November 2026)

**Measured token cost.** `token_cost` is 4700 (was 3600), the cost usebpm.dev measures from `SKILL.md` at about 4 characters per token, rounded to the nearest 100.

### v4.1.2 (October 2026)

**Source credits and links.** Source credits name the author and dataset only, and the goose link points at `aaif-goose/goose`.

### v4.1.1 (October 2026)

**Install from bpm.** Installation uses `bpm install rp-why`; the `block/agent-skills` repo is archived. The docs list all seven diagnostic zones, including Leveraging. Tests pin the zone and tier rules.

### v4.0 (June 2026)

**Three Dimensions model.** The skill now tracks DOK, TM (Orchestra Tiers), and ADT (diagnostic zones) as three interconnected dimensions rather than the previous two-axis Gas Town x DOK model.

**What's new:**
- **Orchestra Model replaces Gas Town stages** - Six tiers (Solo through Virtuoso) describe how deliberately you coordinate AI tools. More intuitive than the 8-stage Gas Town scale and directly tied to observable session behavior.
- **Six diagnostic zones** replace four quadrants - Frontier, Growing, Expected, Thinking Ahead, Underutilizing, Overpowered. Derived from the TM x DOK matrix.
- **Compression tracking** - Detects when short prompts carry complex intent due to established context. Compression % appears in every report as a trust signal.
- **Adjusted DOK** - Primary DOK number now accounts for compression (+1 level for compressed prompts, capped at 4). Raw DOK still available.
- **DOK 3+4 %** - Aggregate metric showing proportion of strategic/extended thinking. The primary growth signal.
- **`/rp-why baseline` command** - Alias for `/rp-why init`. Both work identically.
- **`/rp-why overall` command** - New longitudinal report with phase analysis, rolling averages, floor tracking, peak DOK, and growth narrative.
- **Phase analysis** - Auto-detects trajectory shifts in the overall report.
- **Floor tracking** - Monitors the lowest DOK on routine days. A rising floor means the starting point is no longer reproducible.
- **Contextual growth nudges** - Nudges are now specific to your diagnostic zone rather than generic.
- **Backward compatibility** - v3 baselines (Gas Town x DOK, quadrant terminology) auto-migrate when loaded. No data loss.

**What's removed:**
- Gas Town stage numbers (1-8) no longer appear in reports. Orchestra Tiers (1-6) replace them.
- "Quadrant" terminology replaced by "diagnostic zone."
- Generic growth nudges replaced by zone-specific contextual nudges.

**Migration path:** Run `/rp-why init` to generate a fresh v4 baseline. Or do nothing - existing v3 baselines are auto-migrated on first read.

### v3.0 (February 2026)

- Quadrant visualization (Frontier, Growing, Thinking Ahead, Underutilizing)
- Growth nudges and reflection prompts
- Baseline comparison with `/rp-why compare`
- Target user profiles

### v2.x (January 2026)

- Integration matrix (Gas Town x DOK)
- Target profiles
- Baseline generation from session history

### v1.x (December 2025)

- Initial Gas Town stages
- Basic DOK tracking
