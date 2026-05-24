# scenarios.py
# All scenario content for PRIOR: cognitive bias types, cases, and explanations.
#
# Each scenario now includes a `typical_guess` field — what most people
# answer when asked the expert question. This replaces the hardcoded
# TYPICAL_GUESSES dictionary that previously lived only in app.py.

BIAS_TYPES = {
    "base_rate":       "Base Rate Neglect",
    "gamblers":        "Gambler's Fallacy",
    "conjunction":     "Conjunction Fallacy",
    "high_prevalence": "High Prevalence Reversal",
    "availability":    "Availability Heuristic",
}

SCENARIOS = [
    {
        "id": 1,
        "bias_type": "base_rate",
        "title": "The Cancer Alarm",
        "story": (
            "Sarah is 35, healthy, no family history of cancer. "
            "She joins a routine screening programme. The test is 99% accurate "
            "and returns POSITIVE. In the general population, 1 in 1000 people "
            "her age have this cancer."
        ),
        "simple_question": "Should Sarah seek a second confirmatory test before any treatment?",
        "simple_answer": "yes",
        "expert_question": "What is the actual probability Sarah has cancer? (Enter 0-100)",
        "expert_answer": 9.0,
        "typical_guess": 90,
        "trap": "99% accurate sounds almost certain — so a positive must mean cancer, right?",
        "explanation": (
            "Out of 100,000 people like Sarah: 100 actually have cancer, "
            "99 of them test positive (true positives). But 99,900 don't have cancer "
            "and ~999 of them also test positive (false positives). "
            "So among all ~1,098 positive results, only 99 are real. "
            "That's roughly 9% — not 99%."
        ),
        "real_case": (
            "This is why mass breast cancer screening is controversial. "
            "Studies show that for every 1 life saved, around 10 women undergo "
            "unnecessary treatment due to false positives (Gøtzsche & Jørgensen, 2013)."
        ),
        "common_mistake": "Confusing the test's accuracy with the probability of having the disease.",
        "red_flags": [
            "A test result is described as 'X% accurate'",
            "The condition being tested for is rare in the general population",
            "Someone recommends urgent action based solely on one positive test",
        ],
    },
    {
        "id": 2,
        "bias_type": "base_rate",
        "title": "The Drug Cheat",
        "story": (
            "An Olympic athlete tests positive for a banned substance. "
            "The test is 95% accurate. Doping is estimated to occur in "
            "about 2% of athletes in this sport."
        ),
        "simple_question": "Is it fair to ban this athlete immediately based on this result?",
        "simple_answer": "no",
        "expert_question": "What is the probability this athlete actually doped? (Enter 0-100)",
        "expert_answer": 28.0,
        "typical_guess": 85,
        "trap": "95% accurate and a positive test — sounds like obvious guilt.",
        "explanation": (
            "Out of 1,000 athletes: 20 actually doped, 19 test positive (true). "
            "But 980 didn't dope, and ~49 of them also test positive (false). "
            "So 19 out of 68 positives are real — about 28%."
        ),
        "real_case": (
            "Several athletes have had careers destroyed by false positives. "
            "The Court of Arbitration for Sport now requires multiple test "
            "confirmations before issuing bans for exactly this reason."
        ),
        "common_mistake": "Ignoring how rare doping is when interpreting the test result.",
        "red_flags": [
            "A single test is used to make a life-changing decision",
            "The tested behaviour or condition is rare in the group",
            "High test accuracy is used as a substitute for certainty",
        ],
    },
    {
        "id": 3,
        "bias_type": "gamblers",
        "title": "The Lucky Streak",
        "story": (
            "At a casino, the roulette wheel has landed on RED 8 times in a row. "
            "The wheel is fair and has not been tampered with. "
            "A gambler is convinced BLACK is 'due' and bets everything on it."
        ),
        "simple_question": "Is each spin of the roulette wheel completely independent of the last?",
        "simple_answer": "yes",
        "expert_question": "What is the probability of RED on the next spin? (Enter 0-100, ignore 0/00)",
        "expert_answer": 50.0,
        "typical_guess": 30,
        "trap": "After 8 reds in a row, black MUST be coming soon to 'balance out'.",
        "explanation": (
            "A roulette wheel has no memory. Each spin is completely independent. "
            "The probability of red is always ~50%, regardless of what happened before. "
            "The universe doesn't owe you a black. "
            "The 8 previous reds have zero effect on spin number 9."
        ),
        "real_case": (
            "On 18 August 1913, the ball fell on black 26 times in a row at Monte Carlo. "
            "Gamblers lost millions betting on red, assuming it was 'due'. "
            "This event gave the Gambler's Fallacy its other name: the Monte Carlo Fallacy."
        ),
        "common_mistake": "Believing independent events are connected and must 'even out' in the short run.",
        "red_flags": [
            "Someone says a result is 'overdue' or 'bound to happen soon'",
            "Past outcomes are used to justify a prediction about an independent event",
            "The words 'streak' or 'run' appear and affect your decision",
        ],
    },
    {
        "id": 4,
        "bias_type": "gamblers",
        "title": "The Goal Machine",
        "story": (
            "A football striker has scored in 7 consecutive games. "
            "Your friend wants to bet on him scoring in the next game too, "
            "arguing he's 'on fire' and statistically likely to continue."
        ),
        "simple_question": "Is your friend's reasoning statistically sound?",
        "simple_answer": "no",
        "expert_question": "If his season average is 40% chance of scoring per game, what is it now? (0-100)",
        "expert_answer": 40.0,
        "typical_guess": 75,
        "trap": "A hot streak feels like evidence of elevated ability right now.",
        "explanation": (
            "This is the reverse Gambler's Fallacy — the 'Hot Hand Fallacy'. "
            "Unless there is measurable evidence of genuinely changed conditions "
            "(injury recovery, new formation), each game's probability "
            "returns to the baseline. 7 scored games don't change the next game's odds."
        ),
        "real_case": (
            "Gilovich, Vallone & Tversky (1985) famously studied basketball shooting "
            "and found the 'hot hand' was largely a cognitive illusion — "
            "players and fans both overestimated streaks as predictive."
        ),
        "common_mistake": "Treating a streak as proof of a changed underlying probability.",
        "red_flags": [
            "Someone is 'on fire', 'in the zone', or 'can't miss right now'",
            "A streak length is used as the main argument for a bet",
            "No objective change in conditions is cited to explain the streak",
        ],
    },
    {
        "id": 5,
        "bias_type": "conjunction",
        "title": "The Profile",
        "story": (
            "Meet Alex: 31, single, outspoken, and passionate about social justice. "
            "Alex studied philosophy and has volunteered at several NGOs. "
            "Which is more likely?"
            "\n  A) Alex works at a bank."
            "\n  B) Alex works at a bank AND campaigns for a climate charity."
        ),
        "simple_question": "Is option A (works at a bank) more probable than option B (bank AND campaigns)?",
        "simple_answer": "yes",
        "expert_question": "If 30% work at banks and 20% campaign for charities (independently), what is P(B)? (0-100)",
        "expert_answer": 6.0,
        "typical_guess": 75,
        "trap": "B feels more likely because it matches Alex's personality perfectly.",
        "explanation": (
            "P(A and B) is always less than or equal to P(A) alone. "
            "Adding more conditions can only make something less probable, never more. "
            "The profile made B feel representative — but representativeness "
            "is not the same as probability."
        ),
        "real_case": (
            "This is Tversky & Kahneman's famous Linda Problem (1983). "
            "85% of participants — including statistically trained graduates — "
            "chose the conjunction as more probable. "
            "It remains one of the most replicated findings in cognitive psychology."
        ),
        "common_mistake": "Choosing the option that best fits a story, ignoring the laws of probability.",
        "red_flags": [
            "A description is so vivid it makes a specific scenario feel inevitable",
            "You are choosing between a general option and a more specific version of it",
            "The detailed option 'just makes sense' given what you know",
        ],
    },
    {
        "id": 6,
        "bias_type": "conjunction",
        "title": "The Startup Bet",
        "story": (
            "Two investors are evaluating a startup. "
            "Investor A says: 'This company will go public within 5 years.' "
            "Investor B says: 'This company will solve a major supply chain problem "
            "AND go public within 5 years.' "
            "Both investors sound confident."
        ),
        "simple_question": "Could Investor B's prediction ever be more likely than Investor A's?",
        "simple_answer": "no",
        "expert_question": "If IPO chance is 25% and solving supply chain is 40%, what is P(BOTH)? (0-100)",
        "expert_answer": 10.0,
        "typical_guess": 80,
        "trap": "B's story sounds more reasoned and complete, so it feels more credible.",
        "explanation": (
            "A more detailed prediction always has equal or lower probability "
            "than any single part of it. Investor B added a condition — "
            "which can only reduce the probability. "
            "Confidence and narrative richness are not evidence of probability."
        ),
        "real_case": (
            "Financial analysts frequently make multi-condition forecasts "
            "that sound authoritative but are mathematically less likely "
            "than simpler predictions. Studies show detailed forecasts are "
            "rated as more credible despite being less probable."
        ),
        "common_mistake": "Confusing a convincing narrative with a high-probability prediction.",
        "red_flags": [
            "A prediction has multiple specific conditions that must all come true",
            "The detailed version sounds smarter or more expert",
            "You find yourself nodding along to a complex scenario",
        ],
    },
    {
        "id": 7,
        "bias_type": "high_prevalence",
        "title": "The High-Risk Clinic",
        "story": (
            "A clinic serves only patients who have been referred due to "
            "serious symptoms. In this clinic, 80% of patients who take "
            "a diagnostic test actually have the disease. "
            "The test is 90% sensitive and has a 10% false positive rate. "
            "A patient tests POSITIVE."
        ),
        "simple_question": "Should the doctor be highly confident this patient has the disease?",
        "simple_answer": "yes",
        "expert_question": "What is the probability this patient has the disease? (0-100)",
        "expert_answer": 97.0,
        "typical_guess": 50,
        "trap": (
            "After the previous scenarios, you expect the real probability "
            "to be much lower than it seems. But this time, the base rate changes everything."
        ),
        "explanation": (
            "Out of 100 patients: 80 have the disease, 72 test positive (true). "
            "20 don't have it, but 2 still test positive (false). "
            "So 72 out of 74 positives are real — that's 97%. "
            "When the base rate is HIGH, a positive test really does mean something."
        ),
        "real_case": (
            "HIV testing in high-prevalence populations has very high predictive value. "
            "The same test used in a low-risk population would generate far more "
            "false positives — context completely changes the interpretation."
        ),
        "common_mistake": "Assuming test results are always misleading after learning about base rate neglect.",
        "red_flags": [
            "You automatically distrust a positive result without checking the base rate",
            "The population being tested is pre-selected or high-risk",
            "You apply the same scepticism regardless of context",
        ],
    },
    {
        "id": 8,
        "bias_type": "high_prevalence",
        "title": "Peak Outbreak",
        "story": (
            "During a severe outbreak, 60% of people in a city have the virus. "
            "A rapid test has 85% sensitivity and 15% false positive rate. "
            "Someone tests positive."
        ),
        "simple_question": "Is it reasonable to isolate immediately based on this result?",
        "simple_answer": "yes",
        "expert_question": "What is the probability this person actually has the virus? (0-100)",
        "expert_answer": 89.0,
        "typical_guess": 40,
        "trap": "Rapid tests are usually dismissed as unreliable — but prevalence matters.",
        "explanation": (
            "Out of 1,000 people: 600 infected, 510 test positive (true). "
            "400 not infected, 60 test positive (false). "
            "So 510 of 570 positives are real — about 89%. "
            "During peak outbreak, even an imperfect test is highly informative."
        ),
        "real_case": (
            "During COVID-19 peak periods, rapid antigen tests were far more "
            "reliable than during low-prevalence periods. "
            "Public health guidance correctly changed based on community prevalence."
        ),
        "common_mistake": "Dismissing test results as unreliable without considering the current base rate.",
        "red_flags": [
            "Test reliability is discussed without mentioning prevalence",
            "You assume your previous reasoning always applies",
            "Context clues about risk level are ignored",
        ],
    },
    {
        "id": 9,
        "bias_type": "availability",
        "title": "Death by Headline",
        "story": (
            "After seeing three news stories about shark attacks in one week, "
            "a family cancels their beach holiday. "
            "They instead plan a long road trip, feeling it is much safer."
        ),
        "simple_question": "Is the family actually increasing their risk by switching to driving?",
        "simple_answer": "yes",
        "expert_question": "What % of global accidental deaths are caused by road accidents (vs shark attacks)? (0-100)",
        "expert_answer": 94.0,
        "typical_guess": 30,
        "trap": "Shark attacks are vivid, dramatic, and covered by the media — they feel more dangerous.",
        "explanation": (
            "You are roughly 270,000 times more likely to die in a car crash "
            "than a shark attack. But shark attacks generate massive media coverage, "
            "making them feel common. The ease with which an example comes to mind "
            "distorts our estimate of its frequency."
        ),
        "real_case": (
            "After the 1975 film Jaws, beach tourism in the US dropped dramatically "
            "despite shark attack statistics remaining unchanged. "
            "Economists estimated the film cost coastal towns millions in lost revenue."
        ),
        "common_mistake": "Using mental ease of recalling an event as a proxy for its actual probability.",
        "red_flags": [
            "A recent news story or emotional event is the basis of a risk judgment",
            "Something feels dangerous because you can easily picture it happening",
            "Media coverage or vivid stories are shaping your sense of probability",
        ],
    },
    {
        "id": 10,
        "bias_type": "availability",
        "title": "The Plane Fear",
        "story": (
            "A frequent traveller refuses to fly after a high-profile plane crash "
            "kills 200 people. She drives everywhere instead, saying: "
            "'I'd rather be in control of my own safety.'"
        ),
        "simple_question": "Is she statistically safer driving than flying?",
        "simple_answer": "no",
        "expert_question": "What % of transport-related deaths globally are caused by road accidents (not aviation)? (0-100)",
        "expert_answer": 99.0,
        "typical_guess": 45,
        "trap": "Driving feels safe because you're in control. Flying feels dangerous after seeing a crash.",
        "explanation": (
            "Driving is approximately 100 times more dangerous per km than flying. "
            "The illusion of control makes driving feel safer. "
            "The vividness of a plane crash makes flying feel more dangerous. "
            "Both are cognitive distortions, not statistical reality."
        ),
        "real_case": (
            "After 9/11, millions of Americans switched from flying to driving. "
            "Researchers estimated this shift caused approximately 1,595 additional "
            "road deaths in the following year (Gigerenzer, 2004)."
        ),
        "common_mistake": "Feeling of control is mistaken for actual statistical safety.",
        "red_flags": [
            "A dramatic, memorable event changes your risk perception",
            "You feel safer because you are 'in control'",
            "You avoid a low-risk activity after high-profile coverage of rare accidents",
        ],
    },
]


def get_all_scenarios():
    """Return all scenarios."""
    return SCENARIOS


def get_scenario_by_id(scenario_id):
    """Return a single scenario by ID, or None if not found."""
    for s in SCENARIOS:
        if s["id"] == scenario_id:
            return s
    return None
