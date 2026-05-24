# events.py
# Narrative easter eggs for PRIOR — triggered by game state and player choices.
#
# Events fire as full-screen interruptions (in app.py) or dramatic terminal
# moments (in main.py). Each event fires at most once per game.
#
# Pre-answer events ("phase": "pre") fire before the player commits.
# Post-answer events ("phase": "post") fire after.

import random

# ── Event definitions ─────────────────────────────────────────────────────────
# "trigger": callable(scenario, answer, correct, player, game_state) → bool
#            answer is None for pre-answer events
# "lines":   list of (speaker, text) — speaker "" = narrator, else VP name
# "phase":   "pre" | "post"

NARRATIVE_EVENTS = [

    # ── PRE-ANSWER: shown before the player decides ──────────────────────────

    {
        "id": "intro_round_1",
        "phase": "pre",
        "trigger": lambda s, ans, correct, p, gs: p.total_rounds == 0,
        "lines": [
            ("", "Before you answer —"),
            ("", "consider that you have made thousands of probability"),
            ("", "judgements in your life."),
            ("", ""),
            ("", "You were wrong about most of them."),
            ("", ""),
            ("", "You didn't know that, either."),
        ],
    },

    {
        "id": "last_round_warning",
        "phase": "pre",
        "trigger": lambda s, ans, correct, p, gs: gs.get("round_num", 0) == gs.get("total_rounds", 10),
        "lines": [
            ("", "Final round."),
            ("", ""),
            ("", "Everything you think you've learned"),
            ("", "may be working against you right now."),
            ("", ""),
            ("REYES", "I've seen people get the first nine right"),
            ("REYES", "and fall apart on the last one."),
            ("REYES", "The pattern you've found —"),
            ("REYES", "is probably not a pattern."),
        ],
    },

    {
        "id": "base_rate_pre",
        "phase": "pre",
        "trigger": lambda s, ans, correct, p, gs: (
            s["bias_type"] == "base_rate"
            and p.total_rounds > 0
            and gs.get("base_rate_seen", 0) == 0
        ),
        "lines": [
            ("HAYASHI", "Numbers. Again."),
            ("HAYASHI", "I've never needed numbers."),
            ("HAYASHI", "I just know."),
            ("", ""),
            ("CHEN", "I asked around."),
            ("CHEN", "Everyone agrees on this one."),
            ("", ""),
            ("REYES", "They're both wrong."),
            ("REYES", "As usual."),
        ],
    },

    # ── POST-ANSWER: shown after the player commits ──────────────────────────

    {
        "id": "cancer_wrong",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: s["id"] == 1 and not correct,
        "lines": [
            ("HAYASHI", "You agreed with me."),
            ("", ""),
            ("", "In the real version of this case,"),
            ("", "the patient skipped the second test."),
            ("", "The tumour was benign."),
            ("", "She never found out."),
            ("", ""),
            ("", "Most people don't."),
        ],
    },

    {
        "id": "cancer_correct",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: s["id"] == 1 and correct,
        "lines": [
            ("HAYASHI", "...you want a second test."),
            ("", ""),
            ("HAYASHI", "Fine."),
            ("", ""),
            ("HAYASHI", "I wouldn't have."),
        ],
    },

    {
        "id": "monte_carlo",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: s["id"] == 3 and not correct,
        "lines": [
            ("", "Monte Carlo. August 18, 1913."),
            ("", ""),
            ("", "The ball fell on black 26 consecutive times."),
            ("", "Gamblers lost millions betting on red."),
            ("", ""),
            ("", "They were certain it was due."),
            ("", ""),
            ("", "You just made the same calculation they did."),
        ],
    },

    {
        "id": "conjunction_wrong",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: s["id"] == 5 and not correct,
        "lines": [
            ("CHEN", "You chose B. Same as me."),
            ("", ""),
            ("CHEN", "We both felt B fit her better."),
            ("CHEN", "Option A is sixteen times more probable."),
            ("", ""),
            ("CHEN", "But B felt right."),
            ("", ""),
            ("", "Feeling is a very convincing liar."),
        ],
    },

    {
        "id": "conjunction_correct",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: s["id"] == 5 and correct,
        "lines": [
            ("CHEN", "You chose A."),
            ("", ""),
            ("CHEN", "...I don't understand."),
            ("CHEN", "B is so clearly her."),
            ("", ""),
            ("REYES", "That's the point, Chen."),
        ],
    },

    {
        "id": "high_prevalence_correct",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            s["bias_type"] == "high_prevalence" and correct
        ),
        "lines": [
            ("REYES", "You read the context."),
            ("", ""),
            ("REYES", "Most people apply the same scepticism"),
            ("REYES", "regardless of the base rate."),
            ("", ""),
            ("REYES", "You didn't."),
            ("", ""),
            ("REYES", "That's rarer than you think."),
        ],
    },

    {
        "id": "high_prevalence_wrong",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            s["bias_type"] == "high_prevalence" and not correct
        ),
        "lines": [
            ("REYES", "You overcorrected."),
            ("", ""),
            ("REYES", "You learned to distrust positive tests."),
            ("REYES", "You applied that lesson here."),
            ("", ""),
            ("REYES", "Where it didn't belong."),
            ("", ""),
            ("", "Learning a rule and knowing when it"),
            ("", "doesn't apply are different skills."),
        ],
    },

    {
        "id": "three_wrong_streak",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: gs.get("wrong_streak", 0) >= 3,
        "lines": [
            ("", "Three wrong answers."),
            ("", ""),
            ("", "Your brain is filling the gaps"),
            ("", "with emotion."),
            ("", ""),
            ("", "This is not a flaw."),
            ("", "It kept your ancestors alive."),
            ("", ""),
            ("", "It is losing you points."),
        ],
    },

    {
        "id": "three_correct_streak",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: gs.get("correct_streak", 0) >= 3,
        "lines": [
            ("HAYASHI", "Three in a row."),
            ("", ""),
            ("HAYASHI", "Lucky."),
            ("", ""),
            ("CHEN", "Or the game is too easy."),
            ("", ""),
            ("REYES", "Or you found a pattern that isn't there."),
            ("REYES", "Be careful."),
        ],
    },

    {
        "id": "max_bet_loss",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            gs.get("last_wager", 0) == 50 and not correct
            and gs.get("max_bet_losses", 0) == 1
        ),
        "lines": [
            ("HAYASHI", "Maximum confidence."),
            ("HAYASHI", "I respect that."),
            ("", ""),
            ("HAYASHI", "That's exactly how I play."),
            ("", ""),
            ("", "That's also exactly how"),
            ("", "casinos stay in business."),
        ],
    },

    {
        "id": "max_bet_loss_again",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            gs.get("last_wager", 0) == 50 and not correct
            and gs.get("max_bet_losses", 0) >= 2
        ),
        "lines": [
            ("HAYASHI", "Again."),
            ("", ""),
            ("", "There's a word for someone who bets"),
            ("", "everything twice on a wrong answer."),
            ("", ""),
            ("CHEN", "We call them regulars."),
        ],
    },

    {
        "id": "availability_wrong",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            s["bias_type"] == "availability" and not correct
        ),
        "lines": [
            ("", "The last thing you read about this topic"),
            ("", "was probably a news article."),
            ("", ""),
            ("", "The news article was probably dramatic."),
            ("", ""),
            ("", "Dramatic things feel more common"),
            ("", "than they are."),
            ("", ""),
            ("HAYASHI", "I read the same article."),
            ("HAYASHI", "Same conclusion."),
        ],
    },

    {
        "id": "gamblers_wrong",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            s["bias_type"] == "gamblers" and not correct
            and s["id"] != 3
        ),
        "lines": [
            ("HAYASHI", "Streaks end. Everyone knows that."),
            ("", ""),
            ("", "The ball does not know about the streak."),
            ("", "The coin has no memory."),
            ("", "The dice are not tired."),
            ("", ""),
            ("", "Only you are keeping score."),
        ],
    },

    {
        "id": "perfect_halfway",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            p.total_rounds == 5 and p.get_accuracy() == 100.0
        ),
        "lines": [
            ("", "Five rounds. Five correct."),
            ("", ""),
            ("REYES", "Statistically, this is unlikely."),
            ("", ""),
            ("REYES", "Either you already knew these biases —"),
            ("REYES", "or you found a pattern in the opponents."),
            ("", ""),
            ("", "Either way:"),
            ("", "knowing the trap exists"),
            ("", "does not make you immune to it."),
        ],
    },

    {
        "id": "low_wager_always",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            gs.get("wager_system", False)
            and p.total_rounds == 5
            and gs.get("max_wager_used", False) is False
        ),
        "lines": [
            ("HAYASHI", "You've never bet more than the minimum."),
            ("", ""),
            ("HAYASHI", "Interesting."),
            ("", ""),
            ("CHEN", "Are you unsure?"),
            ("CHEN", "Or just cautious?"),
            ("", ""),
            ("REYES", "In probability, caution and cowardice"),
            ("REYES", "look identical from the outside."),
        ],
    },

    {
        "id": "final_wrong",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            gs.get("is_final", False) and not correct
        ),
        "lines": [
            ("", "The last question."),
            ("", ""),
            ("", "And you got it wrong."),
            ("", ""),
            ("HAYASHI", "So did I."),
            ("CHEN", "So did I."),
            ("", ""),
            ("REYES", "I didn't."),
            ("REYES", "But I've run these numbers before."),
        ],
    },

    {
        "id": "final_correct",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            gs.get("is_final", False) and correct
        ),
        "lines": [
            ("", "The last question."),
            ("", ""),
            ("", "Correct."),
            ("", ""),
            ("HAYASHI", "..."),
            ("", ""),
            ("REYES", "You know what this means."),
            ("REYES", "You can see the trap."),
            ("", ""),
            ("REYES", "Now go watch what happens"),
            ("REYES", "the next time someone shows you a news story."),
        ],
    },
]


def check_events(scenario, user_answer, correct, player, game_state, fired_events, phase="post"):
    """
    Return a list of events whose trigger conditions are met.

    scenario     : current scenario dict (or None for pre-answer)
    user_answer  : player's answer (None for pre-answer events)
    correct      : bool (False for pre-answer events)
    player       : Player instance
    game_state   : dict with counters
    fired_events : set of already-fired event IDs (modified in place)
    phase        : "pre" | "post"
    """
    to_fire = []
    for event in NARRATIVE_EVENTS:
        if event.get("phase", "post") != phase:
            continue
        eid = event["id"]
        if eid in fired_events:
            continue
        try:
            if event["trigger"](scenario, user_answer, correct, player, game_state):
                fired_events.add(eid)
                to_fire.append(event)
        except Exception:
            pass
    return to_fire[:1]   # fire at most one event per moment to avoid overwhelming the player


# ── Additional events appended here ──────────────────────────────────────────
# These extend NARRATIVE_EVENTS with betting-pattern, achievement, and
# Kakegurui-style psychological events.

_EXTRA_EVENTS = [

    # ── Betting pattern events ────────────────────────────────────────────────

    {
        "id": "always_low_wager",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            gs.get("wager_system", False)
            and p.total_rounds == 6
            and gs.get("max_wager_used") is not True
            and gs.get("mid_wager_used") is not True
        ),
        "lines": [
            ("HAYASHI", "Six rounds."),
            ("HAYASHI", "You haven't bet above the minimum once."),
            ("", ""),
            ("CHEN", "Are you afraid of losing?"),
            ("CHEN", "Or just afraid of being wrong?"),
            ("", ""),
            ("REYES", "There's no difference."),
            ("REYES", "Both mean you already know the answer isn't certain."),
            ("REYES", "Which is actually the correct position."),
            ("REYES", "Statistically."),
        ],
    },

    {
        "id": "always_high_wager",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            p.total_rounds == 5
            and gs.get("low_wager_count", 0) == 0
            and gs.get("max_wager_count", 0) >= 4
        ),
        "lines": [
            ("HAYASHI", "Maximum every round."),
            ("HAYASHI", "I like you."),
            ("", ""),
            ("CHEN", "The others at the table always bet big too."),
            ("CHEN", "Right before they leave."),
            ("", ""),
            ("", "Confidence is not the same as accuracy."),
            ("", "The house knows this."),
            ("", "That's why there is a house."),
        ],
    },

    {
        "id": "bet_big_after_win",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            gs.get("last_wager", 0) == 50
            and gs.get("correct_streak", 0) >= 2
            and correct
        ),
        "lines": [
            ("", "You're on a streak."),
            ("", "So you bet everything."),
            ("", ""),
            ("HAYASHI", "Smart. Ride the wave."),
            ("", ""),
            ("REYES", "The wave doesn't know you're on it."),
        ],
    },

    {
        "id": "bet_small_after_loss",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            gs.get("last_wager", 0) == 10
            and gs.get("wrong_streak", 0) >= 2
        ),
        "lines": [
            ("CHEN", "You pulled back."),
            ("CHEN", "After two wrong answers, you bet the minimum."),
            ("", ""),
            ("", "This is called loss aversion."),
            ("", "It is also a cognitive bias."),
            ("", ""),
            ("HAYASHI", "You can't win if you don't commit."),
            ("REYES", "You can't lose much either."),
            ("REYES", "Both of those statements are true."),
        ],
    },

    # ── Achievement-style psychological events ────────────────────────────────

    {
        "id": "first_correct",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            p.total_rounds == 1 and correct
        ),
        "lines": [
            ("REYES", "Correct."),
            ("", ""),
            ("HAYASHI", "Luck."),
            ("", ""),
            ("CHEN", "Probably."),
            ("", ""),
            ("REYES", "We'll see."),
        ],
    },

    {
        "id": "first_wrong",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            p.total_rounds == 1 and not correct
        ),
        "lines": [
            ("HAYASHI", "Wrong."),
            ("", ""),
            ("HAYASHI", "Don't feel bad."),
            ("HAYASHI", "Everyone gets the first one wrong."),
            ("", ""),
            ("CHEN", "Everyone I know did."),
            ("", ""),
            ("REYES", "That's not a coincidence."),
            ("REYES", "These questions are designed around how humans think."),
            ("REYES", "You thought exactly as intended."),
        ],
    },

    {
        "id": "exactly_fifty_percent",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            p.total_rounds == 6
            and abs(p.get_accuracy() - 50.0) < 1.0
        ),
        "lines": [
            ("", "Six rounds."),
            ("", "Fifty percent accuracy."),
            ("", ""),
            ("CHEN", "That's... basically a coin flip."),
            ("", ""),
            ("HAYASHI", "You might as well have guessed."),
            ("", ""),
            ("REYES", "You did guess."),
            ("REYES", "We all did."),
            ("REYES", "The question is whether you knew that."),
        ],
    },

    {
        "id": "score_negative_territory",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            p.score < 0
        ),
        "lines": [
            ("", "Your score is below zero."),
            ("", ""),
            ("HAYASHI", "Impressive. In the wrong direction."),
            ("", ""),
            ("CHEN", "I've seen this before."),
            ("CHEN", "The people who score negative are always the most confident ones."),
            ("", ""),
            ("", "Confidence is expensive"),
            ("", "when it's wrong."),
        ],
    },

    # ── Kakegurui-style psychological pressure ────────────────────────────────

    {
        "id": "midgame_mirror",
        "phase": "pre",
        "trigger": lambda s, ans, correct, p, gs: (
            gs.get("round_num", 0) == 6
            and p.get_accuracy() < 50
        ),
        "lines": [
            ("", "Round six."),
            ("", ""),
            ("", "You have been wrong more than half the time."),
            ("", ""),
            ("HAYASHI", "I've been wrong every time."),
            ("HAYASHI", "I feel fine."),
            ("", ""),
            ("REYES", "That's the problem, Hayashi."),
        ],
    },

    {
        "id": "kakegurui_thrill",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            gs.get("last_wager", 0) == 50
            and not correct
            and gs.get("wrong_streak", 0) == 1
        ),
        "lines": [
            ("HAYASHI", "You feel it, don't you."),
            ("", ""),
            ("HAYASHI", "That thing when you bet everything"),
            ("HAYASHI", "and watch it go wrong."),
            ("", ""),
            ("HAYASHI", "That's not failure."),
            ("HAYASHI", "That's the game."),
            ("", ""),
            ("REYES", "Please don't listen to her."),
        ],
    },

    {
        "id": "silent_reyes",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            p.total_rounds == 8
            and p.get_accuracy() >= 75.0
        ),
        "lines": [
            ("REYES", "You've been right on most of these."),
            ("", ""),
            ("", "..."),
            ("", ""),
            ("REYES", "I want to show you something."),
            ("REYES", "After the game ends — look at which ones you got wrong."),
            ("REYES", "There will be a pattern."),
            ("REYES", "There always is."),
        ],
    },

    {
        "id": "chen_breaks",
        "phase": "post",
        "trigger": lambda s, ans, correct, p, gs: (
            s["bias_type"] == "gamblers"
            and correct
            and gs.get("correct_streak", 0) >= 2
        ),
        "lines": [
            ("CHEN", "You got it right."),
            ("", ""),
            ("CHEN", "I said everyone agreed on the other answer."),
            ("CHEN", "That was... not entirely accurate."),
            ("", ""),
            ("CHEN", "I was trying to see if you'd follow."),
            ("", ""),
            ("REYES", "Now you know what Chen does."),
            ("REYES", "What everyone around you does."),
            ("REYES", "Every day."),
        ],
    },

]

# Merge into the main list
NARRATIVE_EVENTS.extend(_EXTRA_EVENTS)
