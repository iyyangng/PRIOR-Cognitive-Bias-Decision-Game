# toolkit.py
# The cognitive bias decision toolkit — content and file export.

import os
from datetime import datetime

TOOLKIT_CONTENT = {
    "title": "PRIOR — Cognitive Bias Decision Toolkit",
    "biases": [
        {
            "name": "Base Rate Neglect",
            "summary": "We ignore how common something is and focus only on the new evidence.",
            "red_flags": [
                "A test or result is described as 'X% accurate'",
                "The condition is rare in the general population",
                "You are urged to act on a single positive result",
            ],
        },
        {
            "name": "Gambler's Fallacy",
            "summary": "We believe independent events must 'balance out', as if the universe keeps score.",
            "red_flags": [
                "Someone says a result is 'overdue' or 'bound to happen'",
                "Past outcomes are used to predict an independent event",
                "A streak is treated as a sign of what comes next",
            ],
        },
        {
            "name": "Conjunction Fallacy",
            "summary": "A specific story feels more probable than a general one, even though it cannot be.",
            "red_flags": [
                "A detailed description makes one option feel more realistic",
                "You are choosing between a general option and a specific version of it",
                "The detailed option 'just fits' the person or situation",
            ],
        },
        {
            "name": "High Prevalence Reversal",
            "summary": "When something is common, the same test becomes far more reliable — context matters.",
            "red_flags": [
                "You automatically distrust a result without checking the base rate",
                "The population tested is pre-selected or high-risk",
                "You apply blanket scepticism regardless of context",
            ],
        },
        {
            "name": "Availability Heuristic",
            "summary": "We judge probability by how easily an example comes to mind — vivid events feel common.",
            "red_flags": [
                "A recent news story is the basis of your risk judgment",
                "Something feels dangerous because you can easily picture it",
                "Media coverage is shaping your sense of how likely something is",
            ],
        },
    ],
    "three_step_method": [
        "STOP — Before deciding, ask: Am I reacting to a feeling or to data?",
        "SEARCH — What is the actual base rate or frequency of this event?",
        "SCALE — Does the new evidence genuinely change the probability, or just feel like it does?",
    ],
}


def display_toolkit(console):
    """Print the toolkit to the terminal using rich."""
    from rich.panel import Panel
    from rich.table import Table
    from rich import box

    console.print()
    console.print(Panel(
        "[bold]Your Cognitive Bias Decision Toolkit[/bold]",
        style="cyan",
        box=box.DOUBLE
    ))

    # 3-step method
    console.print("\n[bold cyan]The 3-Step Rational Decision Method[/bold cyan]")
    for i, step in enumerate(TOOLKIT_CONTENT["three_step_method"], 1):
        console.print(f"  [cyan]{i}.[/cyan] {step}")

    # Bias table
    console.print("\n[bold cyan]The 5 Biases & Their Red Flags[/bold cyan]")
    for bias in TOOLKIT_CONTENT["biases"]:
        console.print(f"\n[bold]{bias['name']}[/bold]")
        console.print(f"  [italic]{bias['summary']}[/italic]")
        console.print("  [dim]Watch out for:[/dim]")
        for flag in bias["red_flags"]:
            console.print(f"    [red]⚠[/red]  {flag}")


def save_toolkit(player_name):
    """
    Save the toolkit as a plain-text file in the current directory.
    Returns the saved filename.
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"PRIOR_toolkit_{player_name}_{timestamp}.txt"

    lines = []
    lines.append("=" * 60)
    lines.append(f"  {TOOLKIT_CONTENT['title']}")
    lines.append(f"  Saved for: {player_name}  |  {datetime.now().strftime('%d %b %Y %H:%M')}")
    lines.append("=" * 60)
    lines.append("")

    lines.append("THE 3-STEP RATIONAL DECISION METHOD")
    lines.append("-" * 40)
    for i, step in enumerate(TOOLKIT_CONTENT["three_step_method"], 1):
        lines.append(f"{i}. {step}")
    lines.append("")

    lines.append("THE 5 COGNITIVE BIASES")
    lines.append("-" * 40)
    for bias in TOOLKIT_CONTENT["biases"]:
        lines.append(f"\n{bias['name'].upper()}")
        lines.append(f"  {bias['summary']}")
        lines.append("  Red flags:")
        for flag in bias["red_flags"]:
            lines.append(f"    * {flag}")

    lines.append("")
    lines.append("=" * 60)
    lines.append("  Remember: Awareness is the first step to better decisions.")
    lines.append("=" * 60)

    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    return filename