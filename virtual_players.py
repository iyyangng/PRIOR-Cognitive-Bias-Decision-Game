# virtual_players.py
# Three virtual opponents for PRIOR.
#
# Taunts are scenario-aware: each player has lines keyed by bias_type,
# so what they say before the player answers reflects the actual topic —
# not a generic pool. This avoids hardcoding a single personality that
# ignores the scenario content.

import random


class VirtualPlayer:
    """
    Represents a virtual opponent with a fixed reasoning style and personality.

    Before the player answers, each VP delivers a scenario-aware taunt.
    The taunt is drawn from a dict keyed by bias_type, so what HAYASHI says
    about a gambling scenario differs from what he says about a medical test.

    Actual votes are computed before the round starts but shown only after
    the player commits — preventing them from being used as hints.
    """

    def __init__(self, player_id, name, style, color, desc, tendency, taunt_map, fallback_taunts):
        """
        player_id      : short identifier ("A", "B", "C")
        name           : display name
        style          : one-line reasoning label
        color          : hex colour
        desc           : intro flavour text
        tendency       : "wrong" → biased ~80% | "mixed" → correct ~55%
        taunt_map      : dict {bias_type: [taunt strings]} — scenario-aware
        fallback_taunts: list of strings used when bias_type has no specific entry
        """
        self.id             = player_id
        self.name           = name
        self.style          = style
        self.color          = color
        self.desc           = desc
        self.tendency       = tendency
        self.taunt_map      = taunt_map
        self.fallback_taunts = fallback_taunts

    def get_taunt(self, scenario):
        """
        Return a taunt appropriate to this scenario's bias_type.
        Falls back to the generic pool if no specific entry exists.
        """
        bias = scenario.get("bias_type", "")
        pool = self.taunt_map.get(bias, self.fallback_taunts)
        return random.choice(pool)

    def get_simple_vote(self, scenario):
        """
        Return "yes" or "no". "wrong" players are biased ~80% of the time.
        "mixed" players are correct ~55% of the time.
        """
        wrong   = "yes" if scenario["simple_answer"] == "no" else "no"
        correct = scenario["simple_answer"]
        if self.tendency == "wrong":
            return wrong if random.random() > 0.20 else correct
        return correct if random.random() > 0.45 else wrong

    def get_expert_vote(self, scenario):
        """
        Return a numerical guess (0-100) using scenario["typical_guess"].
        No hardcoded lookup table elsewhere.
        """
        correct = scenario["expert_answer"]
        typical = scenario["typical_guess"]
        if self.tendency == "wrong":
            raw = typical + random.randint(-10, 6) if random.random() > 0.20 \
                  else correct + random.randint(-8, 8)
        else:
            raw = (typical + correct) / 2 + random.randint(-8, 8)
        return int(min(100, max(0, raw)))

    def figure_svg(self, size=52):
        """Return a minimal SVG stick figure."""
        cx = size // 2
        r  = size // 7
        c  = self.color
        return (
            f'<svg width="{size}" height="{int(size*1.3)}" xmlns="http://www.w3.org/2000/svg">'
            f'<circle cx="{cx}" cy="{r+2}" r="{r}" fill="rgba(0,0,0,0.25)" stroke="{c}" stroke-width="1.5"/>'
            f'<line x1="{cx}" y1="{r*2+2}" x2="{cx}" y2="{int(size*0.7)}" stroke="{c}" stroke-width="1.5"/>'
            f'<line x1="{int(cx*0.35)}" y1="{int(size*0.46)}" x2="{int(cx*1.65)}" y2="{int(size*0.46)}" stroke="{c}" stroke-width="1.5"/>'
            f'<line x1="{cx}" y1="{int(size*0.7)}" x2="{int(cx*0.45)}" y2="{int(size*1.18)}" stroke="{c}" stroke-width="1.5"/>'
            f'<line x1="{cx}" y1="{int(size*0.7)}" x2="{int(cx*1.55)}" y2="{int(size*1.18)}" stroke="{c}" stroke-width="1.5"/>'
            f'</svg>'
        )

    def __repr__(self):
        return f"VirtualPlayer(id={self.id!r}, name={self.name!r})"


# ─────────────────────────────────────────────────────────────────────────────
# HAYASHI — gut instinct, almost always wrong, arrogant
# Taunts are dismissive and certain regardless of scenario,
# but the framing shifts to match the topic.
# ─────────────────────────────────────────────────────────────────────────────
_HAYASHI_TAUNTS = {
    "base_rate": [
        "The test said positive. What more do you need?",
        "You don't need statistics. The answer is obvious.",
        "When something tests positive, it's positive. Simple.",
    ],
    "gamblers": [
        "Streaks end. Anyone who's watched a game knows that.",
        "I can feel when something's about to change.",
        "After that many in a row, the odds have to shift. They always do.",
    ],
    "conjunction": [
        "The detailed answer is always the real one.",
        "I know her type. The profile is obvious.",
        "More information means a better answer. Always.",
    ],
    "high_prevalence": [
        "Tests are unreliable. I've always said that.",
        "One positive result means nothing.",
        "I wouldn't trust any test. My gut is better.",
    ],
    "availability": [
        "I read about this last week. I know how common it is.",
        "It's everywhere in the news. Draw your own conclusions.",
        "If you keep seeing it, there's a reason for that.",
    ],
}
_HAYASHI_FALLBACK = [
    "I've already decided. Have you?",
    "Trust what you feel. Logic is just dressed-up fear.",
    "I don't need to think about this one.",
]

# ─────────────────────────────────────────────────────────────────────────────
# CHEN — crowd logic, follows consensus, sometimes deliberately misleading
# Taunts invoke social proof specific to each bias type.
# ─────────────────────────────────────────────────────────────────────────────
_CHEN_TAUNTS = {
    "base_rate": [
        "Everyone I know would trust a 99% accurate test.",
        "My doctor says a positive is a positive. Who am I to argue?",
        "Most people wouldn't question this result.",
    ],
    "gamblers": [
        "Everyone at the table agrees. The streak can't last forever.",
        "I asked around. They all think it's due.",
        "When the whole crowd says one thing, I listen.",
    ],
    "conjunction": [
        "She clearly fits B. Everyone who reads this says B.",
        "The detailed option is more complete. More people choose it.",
        "I've discussed this with others. The consensus is clear.",
    ],
    "high_prevalence": [
        "My whole group is sceptical about test results. Join us.",
        "We've all been burned by false positives before.",
        "Nobody I know trusts these tests anymore.",
    ],
    "availability": [
        "It's been all over the news. The risk is real.",
        "Everyone I know is worried about this. For good reason.",
        "When people keep talking about something, there's usually something to it.",
    ],
}
_CHEN_FALLBACK = [
    "Everyone I know would go the same way.",
    "When everyone agrees, someone's always right.",
    "The majority can't be wrong. Can they?",
]

# ─────────────────────────────────────────────────────────────────────────────
# REYES — data-aware, cryptic, usually right but sometimes hints at the wrong frame
# Taunts are Socratic — they point at the key variable without revealing the answer.
# ─────────────────────────────────────────────────────────────────────────────
_REYES_TAUNTS = {
    "base_rate": [
        "Before you answer — how common is this condition in this population?",
        "The test accuracy is one number. There's another number you're not seeing.",
        "What percentage of people like this actually have it? That number matters.",
    ],
    "gamblers": [
        "Does the wheel remember the last spin?",
        "Independence. Look for whether these events are linked.",
        "The question isn't what happened before. It's what the mechanism is.",
    ],
    "conjunction": [
        "P(A and B) versus P(A). Which is always larger?",
        "More conditions. More specificity. What does that do to probability?",
        "The profile feels complete. Is that the same as likely?",
    ],
    "high_prevalence": [
        "You've learned to distrust positive tests. Check whether that applies here.",
        "The base rate in this population — is it the same as last time?",
        "Context has shifted. Have you noticed?",
    ],
    "availability": [
        "How often do you actually hear about the alternative?",
        "News coverage and frequency are not the same variable.",
        "What comes to mind easily isn't necessarily what happens most.",
    ],
}
_REYES_FALLBACK = [
    "You're missing a variable.",
    "The numbers don't lie. But they do mislead.",
    "Context matters here. Are you reading it?",
]


# ── The three virtual opponents ───────────────────────────────────────────────
VIRTUAL_PLAYERS = [
    VirtualPlayer(
        "A", "HAYASHI", "Gut Instinct", "#c80028",
        "bets the feeling, every time",
        "wrong",
        _HAYASHI_TAUNTS, _HAYASHI_FALLBACK,
    ),
    VirtualPlayer(
        "B", "CHEN", "Crowd Logic", "#c9a227",
        "does what everyone else does",
        "wrong",
        _CHEN_TAUNTS, _CHEN_FALLBACK,
    ),
    VirtualPlayer(
        "C", "REYES", "Data Read", "#4da860",
        "consults the numbers... sometimes",
        "mixed",
        _REYES_TAUNTS, _REYES_FALLBACK,
    ),
]


def get_taunts(scenario):
    """Return {player_id: taunt_string} for the given scenario."""
    return {vp.id: vp.get_taunt(scenario) for vp in VIRTUAL_PLAYERS}


def get_simple_votes(scenario):
    """Return {player_id: 'yes'/'no'} for all virtual players."""
    return {vp.id: vp.get_simple_vote(scenario) for vp in VIRTUAL_PLAYERS}


def get_expert_votes(scenario):
    """Return {player_id: int} for all virtual players."""
    return {vp.id: vp.get_expert_vote(scenario) for vp in VIRTUAL_PLAYERS}
