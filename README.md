# PRIOR — Cognitive Bias Decision Game

A terminal-based (and optional Streamlit web) game that teaches five cognitive
biases through real-world probability scenarios. Players answer questions, see
where their reasoning went wrong, and receive a personalised diagnosis at the end.

---

## How to Run

### Terminal version (primary — assessed)

```
python main.py
```

Requires: `pip install rich`

### Web version (optional bonus)

```
streamlit run app.py
```

Requires: `pip install streamlit plotly rich`

---

## File Overview

```
main.py           Terminal entry point. Orchestrates the game loop.
app.py            Streamlit web version. Shares all logic with main.py.
game_engine.py    GameEngine class: scenario selection, evaluation, scoring.
player.py         Player class: tracks score, history, and bias performance.
scenarios.py      All 10 scenario dicts and BIAS_TYPES reference.
achievements.py   AchievementTracker class + ACHIEVEMENTS definitions.
virtual_players.py  VirtualPlayer class + the three AI opponents.
display.py        All terminal output (rich) + recursive input validation.
report.py         generate_report() and save_report() functions.
toolkit.py        Toolkit content and file export.
events.py         Narrative event definitions and check_events() trigger logic.
```

---

## How to Play

1. Enter your name and choose a mode:
   - **Intuition** — answer Yes or No, no maths required
   - **Expert** — estimate the exact probability (0–100)

2. Each round presents a real-world scenario involving a cognitive bias. You see
   what the three virtual opponents voted, then give your own answer.

3. After each round you see the correct answer, the explanation, and the
   real-world case that inspired the scenario.

4. After 10 rounds you receive a personalised report showing which biases caught
   you, your accuracy per bias type, and a written diagnosis.

5. You can view a decision toolkit personalised to your weakest areas, and
   optionally save your report as a JSON file.

---

## Modes Compared

| Feature              | Terminal (`main.py`) | Web (`app.py`)          |
|----------------------|----------------------|-------------------------|
| Core game logic      | GameEngine class     | Same GameEngine class   |
| Input validation     | Recursive functions  | Streamlit widgets       |
| Wager mechanic       | No                   | Yes (±10 / ±25 / ±50)  |
| Virtual opponents    | Text display         | SVG stick figures       |
| Report               | Rich table + panel   | Plotly radar chart      |
| Save results         | JSON file            | JSON file               |

The terminal version has no wager mechanic by design. The core skill being
tested is probabilistic reasoning, not risk tolerance — adding wagers to the
terminal would conflate the two. The web version adds wagers as an engagement
layer that suits a browser interface.

---

## Code Structure — Key Design Decisions

### Classes

**`GameEngine`** (`game_engine.py`)
The single source of truth for game rules. Both `main.py` and `app.py` create
one `GameEngine` instance and call its methods — there are no duplicated
evaluation functions between the two entry points.

```python
engine = GameEngine()
selected = engine.select_scenarios(get_all_scenarios())  # recursive
correct, points = engine.evaluate(user_answer, scenario, mode)
```

**`Player`** (`player.py`)
Tracks score, answer history, and per-bias-type accuracy statistics.
Provides `get_weakest_biases()`, `get_accuracy()`, and `summary()` for
the report and toolkit.

**`AchievementTracker`** (`achievements.py`)
Manages all achievement counters (streak, max-bet count, etc.) in one place
rather than scattering them across `session_state`. Both entry points use the
same `tracker.check(player, round_result)` call.

**`VirtualPlayer`** (`virtual_players.py`)
Each of the three AI opponents has a `tendency` ("wrong" or "mixed") that
drives their voting behaviour. Their answers are generated from the scenario's
`typical_guess` field — no hardcoded lookup table elsewhere.

```python
votes = get_simple_votes(scenario)   # {id: "yes"/"no"}
votes = get_expert_votes(scenario)   # {id: int}
```

### Recursion (`game_engine.py`, `display.py`)

`GameEngine._fill_slots()` uses recursion to fill the scenario list to the
target round count. Each call handles one slot; the base case stops when either
the list is full or the pool is empty.

`display.py` uses recursion for input validation: `_read_yes_no()` and
`_read_number()` call themselves if the input is invalid, instead of using a
while-loop.

### No hardcoding

`typical_guess` (what most people answer) lives inside each scenario dict in
`scenarios.py`, not in a separate dictionary keyed by ID. Constants such as
`ROUNDS_PER_GAME`, `POINTS_CORRECT`, and `WAGER_OPTIONS` are defined once on
`GameEngine` and referenced everywhere else.

---

## The Five Cognitive Biases

| Bias | Core mistake |
|------|-------------|
| Base Rate Neglect | Ignoring how rare a condition is when interpreting a test result |
| Gambler's Fallacy | Believing independent events must "even out" over time |
| Conjunction Fallacy | A specific story feels more probable than a general one |
| High Prevalence Reversal | Scepticism misapplied when the base rate is actually high |
| Availability Heuristic | Vivid or recent events feel more common than they are |

---

## Scoring (Expert Mode Thresholds)

In expert mode, answers are judged against adaptive thresholds that scale with
the magnitude of the correct answer:

```
full_thresh    = max(3.0,  min(correct * 0.30,  8.0))   → 10 pts
partial_thresh = max(6.0,  min(correct * 0.55, 15.0))   →  5 pts
outside        → 0 pts
```

This means a question with answer 6% requires an answer in the range 3–9% for
full marks (tight, because the number can be calculated exactly), while a
question with answer 50% accepts 42–58% for full marks.

---

## Advanced Python Concepts Used

- **Classes and OOP** — `GameEngine`, `Player`, `AchievementTracker`,
  `VirtualPlayer` (four distinct classes, each with clear responsibilities)
- **Recursion** — `GameEngine._fill_slots()` for scenario selection;
  `_read_yes_no()` and `_read_number()` in `display.py` for input validation
- **File I/O** — JSON report export (`report.py`), plain-text toolkit export
  (`toolkit.py`)
- **Dictionaries and list comprehensions** — throughout `player.py`,
  `scenarios.py`, and the report generation
- **Module separation** — ten files, each with a single clear responsibility;
  no logic is duplicated between `main.py` and `app.py`
