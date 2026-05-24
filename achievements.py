# achievements.py
# Achievement definitions and unlock logic, encapsulated in AchievementTracker.
#
# Previously, all counters (streak, max_bet_count, etc.) were scattered
# across st.session_state in app.py. Now they live inside one class,
# so both main.py and app.py use the same tracking logic.

ACHIEVEMENTS = {
    "first_step": {
        "icon": "🎯", "name": "First Step",
        "desc": "Completed your first round.",
    },
    "high_roller": {
        "icon": "🎲", "name": "High Roller",
        "desc": "Bet maximum confidence 5 times.",
    },
    "all_in_win": {
        "icon": "💰", "name": "All In",
        "desc": "Bet max confidence and got it right.",
    },
    "cold_logic": {
        "icon": "🧊", "name": "Cold Logic",
        "desc": "3 correct answers in a row.",
    },
    "overconfident": {
        "icon": "😵", "name": "Overconfident",
        "desc": "Bet max and got it wrong 3 times.",
    },
    "humbled": {
        "icon": "💔", "name": "Humbled",
        "desc": "Lost 50+ points in a single round.",
    },
    "calibrated": {
        "icon": "🎓", "name": "Calibrated",
        "desc": "Finished with 70%+ accuracy.",
    },
    "gut_over_logic": {
        "icon": "🌀", "name": "Gut Over Logic",
        "desc": "Got 3 base rate questions wrong — the most common trap.",
    },
    "contrarian": {
        "icon": "🔀", "name": "Contrarian",
        "desc": "Correctly reversed a High Prevalence scenario.",
    },
    "survivor": {
        "icon": "⚡", "name": "Survivor",
        "desc": "Finished the game with fewer than 30 points.",
    },
}


class AchievementTracker:
    """
    Tracks all per-game counters and unlocked achievements in one place.

    Previously these counters were scattered across st.session_state in app.py.
    Encapsulating them here means the same class works for both the terminal
    (main.py) and the web app (app.py) without any changes.
    """

    def __init__(self):
        """Initialise all counters and the set of earned achievements."""
        self.earned     = set()   # keys of unlocked achievements
        self.streak     = 0       # consecutive correct answers
        self.max_bets   = 0       # times the player bet maximum wager
        self.oc_count   = 0       # max-bet wrong count (overconfident)
        self.br_wrong   = 0       # base-rate questions answered wrong

    def check(self, player, round_result):
        """
        Evaluate one round's result and return a list of newly unlocked keys.

        player:       Player instance (used for accuracy, score, total_rounds)
        round_result: dict with keys — correct (bool), points (int),
                      bias_type (str), wager (int, optional), final (bool)
        """
        newly_unlocked = []

        def unlock(key):
            """Add key to earned and record it as newly unlocked."""
            if key not in self.earned:
                self.earned.add(key)
                newly_unlocked.append(key)

        wager   = round_result.get("wager", 0)
        correct = round_result.get("correct", False)
        bias    = round_result.get("bias_type", "")

        # ── Per-round achievements ─────────────────────────────────────────
        if player.total_rounds >= 1:
            unlock("first_step")

        # High roller: bet max 5 times
        if wager == 50:
            self.max_bets += 1
        if self.max_bets >= 5:
            unlock("high_roller")

        # All in win: bet max and correct
        if wager == 50 and correct:
            unlock("all_in_win")

        # Cold logic: 3 correct in a row
        if correct:
            self.streak += 1
        else:
            self.streak = 0
        if self.streak >= 3:
            unlock("cold_logic")

        # Overconfident: max bet + wrong, 3 times
        if wager == 50 and not correct:
            self.oc_count += 1
        if self.oc_count >= 3:
            unlock("overconfident")

        # Humbled: lose 50+ in one round (max wager, wrong)
        if wager >= 50 and not correct:
            unlock("humbled")

        # Gut over logic: 3 base-rate questions wrong
        if bias == "base_rate" and not correct:
            self.br_wrong += 1
        if self.br_wrong >= 2:
            unlock("gut_over_logic")

        # Contrarian: correctly answer a high-prevalence scenario
        if bias == "high_prevalence" and correct:
            unlock("contrarian")

        # ── End-of-game achievements (pass final=True on last round) ───────
        if round_result.get("final"):
            if player.get_accuracy() >= 70:
                unlock("calibrated")
            if player.score < 30:
                unlock("survivor")

        return newly_unlocked

    def get_earned(self):
        """Return a list of full achievement dicts for all earned keys."""
        return [
            {**ACHIEVEMENTS[key], "key": key}
            for key in self.earned
            if key in ACHIEVEMENTS
        ]
