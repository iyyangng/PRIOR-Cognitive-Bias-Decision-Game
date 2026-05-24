# player.py
# Tracks the player's answers, score, and cognitive bias performance.

from scenarios import BIAS_TYPES


class Player:
    """Represents a player session and stores all their performance data."""

    def __init__(self, name, mode):
        """
        Initialise a new player.
        mode: "simple" for yes/no mode, "expert" for numerical mode.
        """
        self.name = name
        self.mode = mode
        self.history = []       # list of result dicts
        self.score = 0
        self.total_rounds = 0

        # Track performance per bias type
        self.bias_stats = {key: {"attempts": 0, "correct": 0} for key in BIAS_TYPES}

    def record_answer(self, scenario, user_answer, correct, points_earned):
        """
        Record one round's result.
        scenario:     the full scenario dict
        user_answer:  what the player entered
        correct:      True if the answer was correct/close enough
        points_earned: int
        """
        self.total_rounds += 1
        self.score += points_earned

        bias = scenario["bias_type"]
        self.bias_stats[bias]["attempts"] += 1
        if correct:
            self.bias_stats[bias]["correct"] += 1

        self.history.append({
            "round": self.total_rounds,
            "scenario_id": scenario["id"],
            "bias_type": bias,
            "bias_name": BIAS_TYPES[bias],
            "title": scenario["title"],
            "user_answer": user_answer,
            "correct": correct,
            "points": points_earned,
        })

    def get_accuracy(self):
        """Return overall accuracy as a percentage."""
        if self.total_rounds == 0:
            return 0.0
        correct_count = sum(1 for r in self.history if r["correct"])
        return (correct_count / self.total_rounds) * 100

    def get_weakest_biases(self):
        """
        Return bias types sorted from weakest to strongest (lowest accuracy first).
        Only includes bias types the player actually encountered.
        """
        results = []
        for key, stats in self.bias_stats.items():
            if stats["attempts"] > 0:
                accuracy = stats["correct"] / stats["attempts"]
                results.append((key, BIAS_TYPES[key], accuracy, stats["attempts"]))
        results.sort(key=lambda x: x[2])   # sort by accuracy ascending
        return results

    def get_strongest_biases(self):
        """Return bias types sorted from strongest to weakest."""
        return list(reversed(self.get_weakest_biases()))

    def get_ending_tier(self):
        """
        Return an ending tier label based on overall accuracy.
        Tier 1 (low) → Tier 3 (high).
        """
        accuracy = self.get_accuracy()
        if accuracy >= 70:
            return "calibrated"
        elif accuracy >= 40:
            return "developing"
        else:
            return "susceptible"

    def summary(self):
        """Return a dict of key stats for display and reporting."""
        return {
            "name": self.name,
            "mode": self.mode,
            "score": self.score,
            "total_rounds": self.total_rounds,
            "accuracy": self.get_accuracy(),
            "weakest_biases": self.get_weakest_biases(),
            "strongest_biases": self.get_strongest_biases(),
            "ending_tier": self.get_ending_tier(),
            "history": self.history,
        }