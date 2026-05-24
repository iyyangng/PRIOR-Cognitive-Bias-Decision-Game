# game_engine.py
# Central game logic for PRIOR: scenario selection, answer evaluation, and scoring.
#
# Having a single GameEngine class means main.py (terminal) and app.py (web)
# share EXACTLY the same rules. No more duplicated or inconsistent functions.

import random


class GameEngine:
    """
    Manages all game rules: constants, scenario selection, and answer evaluation.

    Both the terminal version (main.py) and the web version (app.py) create
    one GameEngine instance and call its methods instead of defining their
    own copies of the same logic.
    """

    # ── Scoring constants ─────────────────────────────────────────────────────
    ROUNDS_PER_GAME = 10
    POINTS_CORRECT  = 10
    POINTS_PARTIAL  = 5
    POINTS_WRONG    = 0

    # Wager options shown in the web app (label → point value)
    WAGER_OPTIONS = {
        "Low wager      ±10 pts": 10,
        "Mid wager      ±25 pts": 25,
        "High wager     ±50 pts": 50,
    }

    def __init__(self, rounds=None):
        """
        Initialise the engine.
        rounds: override the default number of scenarios per game.
        """
        self.rounds = rounds if rounds is not None else self.ROUNDS_PER_GAME

    # ── Scenario selection ────────────────────────────────────────────────────

    def select_scenarios(self, all_scenarios):
        """
        Choose self.rounds scenarios, guaranteeing every bias type appears
        at least once. After seeding one per bias type, recursion fills the
        remaining slots from a shuffled pool.
        """
        # Group all scenarios by their bias type
        by_bias = {}
        for s in all_scenarios:
            by_bias.setdefault(s["bias_type"], []).append(s)

        # Seed: one random scenario per bias type (guaranteed coverage)
        seeded = [random.choice(group) for group in by_bias.values()]

        # Build a shuffled pool of everything not already seeded
        pool = [s for s in all_scenarios if s not in seeded]
        random.shuffle(pool)

        # Recursively fill up to self.rounds total
        chosen = self._fill_slots(seeded, pool)
        random.shuffle(chosen)
        return chosen

    def _fill_slots(self, chosen, pool):
        """
        Recursively append scenarios from pool until chosen reaches self.rounds.

        Base cases:
          - chosen is already long enough
          - pool is empty (no more scenarios to add)
        This is a natural use of recursion: each call handles one slot.
        """
        if len(chosen) >= self.rounds or not pool:
            return chosen[:self.rounds]
        return self._fill_slots(chosen + [pool[0]], pool[1:])

    # ── Answer evaluation ─────────────────────────────────────────────────────

    def evaluate_simple(self, user_answer, scenario):
        """
        Evaluate a yes / no answer.
        Returns (correct: bool, points: int).
        """
        correct = (user_answer == scenario["simple_answer"])
        points  = self.POINTS_CORRECT if correct else self.POINTS_WRONG
        return correct, points

    def evaluate_expert(self, user_answer, scenario):
        """
        Evaluate a numerical probability answer (0-100).

        Uses adaptive thresholds so small correct values (e.g. 6%) are judged
        more precisely than large ones (e.g. 94%). Returns (correct, points).
        """
        correct_val = scenario["expert_answer"]
        diff = abs(float(user_answer) - correct_val)

        # Thresholds scale with the answer's magnitude
        full_thresh    = max(3.0, min(correct_val * 0.30, 8.0))
        partial_thresh = max(6.0, min(correct_val * 0.55, 15.0))

        if diff <= full_thresh:
            return True, self.POINTS_CORRECT
        elif diff <= partial_thresh:
            return True, self.POINTS_PARTIAL
        else:
            return False, self.POINTS_WRONG

    def evaluate(self, user_answer, scenario, mode):
        """
        Dispatch to the correct evaluator based on mode.
        mode: "simple" or "expert".
        Returns (correct: bool, points: int).
        """
        if mode == "simple":
            return self.evaluate_simple(user_answer, scenario)
        return self.evaluate_expert(user_answer, scenario)
