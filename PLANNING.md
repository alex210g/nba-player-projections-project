# NBA Player Performance Prediction Tool — Project Planning

> Living document. Update this as decisions are made. Commit to GitHub after every planning session so nothing is lost.

---

## 1. Project Goal

Build a predictive analytics tool that uses historical NBA game data and contextual
factors to forecast how an individual player will perform in an upcoming game.

**Core concept:**
- Take a player's historical game logs
- Account for contextual variables (opponent, home/away, rest days, back-to-backs,
  opponent defensive strength, etc.)
- Use machine learning to identify patterns in how those factors affect performance
- Generate statistical projections (points, rebounds, assists, +/-, etc.) for a
  specific upcoming game

**Target users:** Fantasy sports players, fantasy bettors, sports bettors.
Potential future users: coaches, analysts.

**Why it's valuable:** Data-driven predictions vs. gut feeling for lineup/betting
decisions. Also serves as a portfolio piece demonstrating data engineering + ML +
full-stack skills.

**Sport scope:** Start with NBA only. Possible future expansion to NFL (larger
fantasy audience) once NBA version is proven.

---

## 2. Timeline & Constraints

- **Type:** Side project (not a class project), self-paced
- **Team:** Solo (author is an Information Systems major, Data Engineering emphasis).
  Professor available as a resource/sounding board.
- **Hard deadline:** Must be complete before graduation
  - Graduation target: Fall 2027 (or Spring 2028 if summer classes aren't taken)
  - Working timeline: ~16-18 months, comfortable pace
- **Portfolio requirement:** Must be public (GitHub) and presentable in a portfolio

### Phase Breakdown (working estimate, will shift)
| Phase | Focus | Target Window |
|---|---|---|
| 1 | Discovery & Architecture | Jun - Jul 2026 |
| 2 | Data Pipeline | Aug - Sep 2026 |
| 3 | Model Development | Oct - Nov 2026 |
| 4 | Backend API | Dec 2026 - Jan 2027 |
| 5 | Frontend & MVP Launch | Feb - Mar 2027 |
| 6 | Enhancement & Features | Apr - Jul 2027 |
| 7 | Portfolio Polish | Aug - Sep 2027 |

---

## 3. Ownership Split

- **Author builds (core skills to demonstrate):**
  - Data pipeline (NBA API → database)
  - Feature engineering (rest days, back-to-backs, opponent stats, matchup history)
  - ML models
  - Backend API
- **AI-assisted:**
  - Frontend UI
  - Possibly deployment configs
- **Collaborative:**
  - Architecture decisions, debugging, code review, planning

> Portfolio framing: be transparent that frontend was AI-assisted; author should be
> able to go deep on every part they claim ownership of, especially data/ML/backend.

---

## 4. Tech Stack (initial direction — confirm in architecture doc)

- **Language:** Python end-to-end
- **Data source:** `nba_api` (unofficial Python library wrapping NBA.com endpoints)
- **Data processing:** pandas
- **ML:** scikit-learn (starting point; may expand)
- **Database:** TBD — leaning PostgreSQL (to avoid hammering the API repeatedly)
- **Backend API:** TBD — Flask or FastAPI
- **Frontend:** Web app first; mobile/desktop possibly later. AI-assisted build.
- **Hosting:** Undecided. Cost-free/cheap options to evaluate (Render, Railway, etc.)

---

## 5. Data Exploration Notes (as of test pulls)

- Test subject: **Keyonte George** (UTA, PG) — chosen for having multiple seasons
  of data (drafted 2023), unlike true rookies with minimal sample size.
- Confirmed `nba_api`'s `playergamelog` endpoint returns per-game rows including:
  GAME_DATE, MATCHUP (home/away + opponent), WL, MIN, PTS, REB, AST, FG_PCT,
  FG3_PCT, PLUS_MINUS, and more.
- `GAME_DATE` comes back as a string (e.g. "Oct 31, 2025") — must be parsed with
  `pd.to_datetime()` before sorting/date math.
- **Not directly available from this endpoint** — must be derived or fetched
  separately:
  - Rest days between games (derivable from GAME_DATE deltas)
  - Back-to-back flag (derivable)
  - Opponent defensive rating / strength (needs separate endpoint/source)
  - Travel distance (not available; would need external data or a proxy)
  - Injuries / lineup context (not available; would need external source)
  - Referee tendencies (not available; low priority)

---

## 6. Open Decisions / Next Steps

- [ ] Finalize MVP requirements doc (user stories, inputs, outputs, in/out of scope,
      success criteria)
- [ ] Architecture overview (data flow: fetch → store → process → predict → display)
- [ ] Database schema design
- [ ] Finalize data requirements (which seasons, which features, refresh cadence)
- [ ] Set up GitHub repo with README + this planning doc
- [ ] Decide success criteria for "is the model good?" (e.g., beat a naive baseline
      like the player's season average)

---

## 7. Design Reference (non-binding)

An interactive mockup was built (AI-assisted, placeholder data/math only) to
explore what the end-user experience could feel like. Key takeaways to carry
into real requirements:

- Clean, immediate presentation of information — user should see the answer
  right away, minimal clicks.
- Input flow: player search → game context (venue, rest, opponent) → run
  projection.
- Output should communicate a **range** (floor/median/ceiling) per stat, not a
  single false-precision number.
- A "why this projection" breakdown (factor-by-factor effect) was well-received
  as a potential differentiator — worth considering for real requirements, not
  just nice-to-have UI.

This mockup is a wireframe/reference only — not code to reuse directly in the
real build.

---

## Changelog

- **[Initial]** Created planning doc consolidating all decisions made in early
  chat-based planning sessions (goal, timeline, ownership split, tech direction,
  data exploration findings, design reference takeaways).