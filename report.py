# report.py
# Generates the personalised cognitive weakness diagnosis report and game ending.

from datetime import datetime
import json
import os

# Personalised advice per bias type
BIAS_ADVICE = {
    "base_rate": {
        "weakness_msg": (
            "You consistently overestimated the meaning of test results. "
            "Your brain jumped straight to the presented accuracy figure "
            "and ignored how rare the condition actually is."
        ),
        "action": (
            "Next time you see a test result, ask: 'How common is this in people like me?' "
            "Find the base rate before interpreting the result."
        ),
    },
    "gamblers": {
        "weakness_msg": (
            "Streaks pulled your intuition away from the true probabilities. "
            "Your brain treated independent events as if they were connected."
        ),
        "action": (
            "Ask yourself: 'Does the previous outcome actually change the next one?' "
            "If not, reset to the baseline probability every time."
        ),
    },
    "conjunction": {
        "weakness_msg": (
            "Vivid descriptions hijacked your probability sense. "
            "You chose the more detailed scenario because it felt right — "
            "even though adding conditions always reduces probability."
        ),
        "action": (
            "When comparing options, ask: 'Is B a subset of A?' "
            "If yes, B cannot be more likely — no matter how convincing the story."
        ),
    },
    "high_prevalence": {
        "weakness_msg": (
            "You applied scepticism uniformly, even when the context called for confidence. "
            "Questioning test results is good — but base rates change everything."
        ),
        "action": (
            "Always check who is being tested. High-risk or pre-selected populations "
            "change the interpretation of a positive result dramatically."
        ),
    },
    "availability": {
        "weakness_msg": (
            "Dramatic or recent events distorted your sense of frequency. "
            "Your brain used mental ease — how quickly an image came to mind — "
            "as a shortcut for actual probability."
        ),
        "action": (
            "When something feels dangerous or likely, look up the actual statistics. "
            "Ask: 'Am I reacting to media coverage or to real frequency data?'"
        ),
    },
}

# Ending text per tier
ENDINGS = {
    "calibrated": {
        "title": "The Calibrated Mind",
        "text": (
            "You demonstrated strong probabilistic reasoning across most scenarios. "
            "Your intuitions were frequently overridden by sound logic. "
            "You are less susceptible to the cognitive traps that drive most financial, "
            "medical, and legal misjudgements. But no mind is perfectly calibrated — "
            "the biases you did fall for are worth remembering."
        ),
        "closing": "The goal is not to eliminate instinct. It is to know when to question it.",
    },
    "developing": {
        "title": "The Developing Reasoner",
        "text": (
            "You showed flashes of strong reasoning, but certain bias types caught you reliably. "
            "This is the most common outcome — most people are calibrated in some areas "
            "and systematically wrong in others. "
            "The patterns in your results reveal exactly where your blind spots are."
        ),
        "closing": "Knowing where your brain makes mistakes is already more than most people have.",
    },
    "susceptible": {
        "title": "The Intuition-Led Thinker",
        "text": (
            "Your instincts dominated your responses. "
            "This is not a character flaw — it is a feature of a brain optimised "
            "for speed, not statistical accuracy. "
            "The same mental shortcuts that got humans through millions of years of evolution "
            "are now poorly matched to a world of statistics, tests, and probabilities."
        ),
        "closing": "The fact that you are here, testing yourself, already changes things.",
    },
}


def generate_report(player, console):
    """Print the full personalised report to the terminal."""
    from rich.panel import Panel
    from rich.table import Table
    from rich import box
    from rich.rule import Rule

    summary = player.summary()
    ending = ENDINGS[summary["ending_tier"]]
    weakest = summary["weakest_biases"]
    strongest = summary["strongest_biases"]

    console.print()
    console.print(Rule("[bold]COGNITIVE DIAGNOSIS REPORT[/bold]", style="cyan"))
    console.print(f"  Subject:   [bold]{summary['name']}[/bold]")
    console.print(f"  Mode:      {'Intuition (Yes/No)' if summary['mode'] == 'simple' else 'Expert (Numerical)'}")
    console.print(f"  Date:      {datetime.now().strftime('%d %b %Y')}")
    console.print(f"  Rounds:    {summary['total_rounds']}")
    console.print(f"  Score:     [bold]{summary['score']}[/bold] pts")
    console.print(f"  Accuracy:  [bold]{summary['accuracy']:.1f}%[/bold]")
    console.print()

    # Bias performance table
    table = Table(title="Performance by Bias Type", box=box.SIMPLE_HEAD, show_lines=False)
    table.add_column("Cognitive Bias", style="dim")
    table.add_column("Attempts", justify="center")
    table.add_column("Correct", justify="center")
    table.add_column("Accuracy", justify="center")

    for key, name, accuracy, attempts in weakest:
        correct = int(accuracy * attempts)
        acc_str = f"{accuracy * 100:.0f}%"
        color = "green" if accuracy >= 0.7 else ("yellow" if accuracy >= 0.4 else "red")
        table.add_row(name, str(attempts), str(correct), f"[{color}]{acc_str}[/{color}]")

    console.print(table)

    # Weaknesses
    if weakest:
        console.print("\n[bold red]Your Cognitive Blind Spot[/bold red]")
        worst_key = weakest[0][0]
        console.print(f"  [red]→[/red] {BIAS_ADVICE[worst_key]['weakness_msg']}")
        console.print(f"\n  [bold]Action:[/bold] {BIAS_ADVICE[worst_key]['action']}")

    # Strength
    if strongest:
        best = strongest[0]
        if best[2] > 0:
            console.print(f"\n[bold green]Your Decision Strength[/bold green]")
            console.print(f"  [green]→[/green] You performed best on [bold]{best[1]}[/bold] ({best[2]*100:.0f}% accuracy).")

    # Ending
    console.print()
    console.print(Panel(
        f"[bold]{ending['title']}[/bold]\n\n{ending['text']}\n\n[italic]{ending['closing']}[/italic]",
        style="cyan",
        box=box.ROUNDED,
        title="Verdict",
    ))


def save_report(player):
    """
    Save the report as a JSON file and return the filename.
    """
    summary = player.summary()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"PRIOR_report_{player.name}_{timestamp}.json"

    data = {
        "generated": datetime.now().isoformat(),
        "player": summary["name"],
        "mode": summary["mode"],
        "score": summary["score"],
        "accuracy_pct": round(summary["accuracy"], 2),
        "ending": summary["ending_tier"],
        "bias_performance": {
            key: {
                "attempts": stats["attempts"],
                "correct": stats["correct"],
                "accuracy_pct": round(stats["correct"] / stats["attempts"] * 100, 1)
                if stats["attempts"] > 0 else None,
            }
            for key, stats in player.bias_stats.items()
        },
        "round_history": summary["history"],
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    return filename