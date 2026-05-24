# display.py
# All terminal display functions for PRIOR, using the rich library.
#
# Input validation functions use recursion: instead of a while-loop,
# each function calls itself when the input is invalid.

import time
from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule
from rich import box

console = Console()


def slow_print(text, delay=0.03):
    """
    Print text character by character for dramatic effect.

    On Unix/macOS: if the user presses Enter (or any key) while a line is
    still animating, the remaining characters are revealed instantly without
    adding a visual newline — the line completes and the next line begins its
    own animation normally. This is achieved by switching the terminal to
    cbreak mode (no echo, immediate character delivery) and polling stdin with
    select.select so keypresses are consumed silently.

    Falls back to plain slow-print on Windows or non-TTY environments.
    """
    import sys
    try:
        import termios, tty, select as _sel
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        tty.setcbreak(fd)          # disable echo; chars available immediately
        flushed = False
        try:
            for char in text:
                if not flushed and _sel.select([sys.stdin], [], [], 0)[0]:
                    sys.stdin.read(1)  # consume the keypress silently
                    flushed = True     # reveal rest of line with no delay
                print(char, end="", flush=True)
                if not flushed:
                    time.sleep(delay)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)
    except Exception:
        # Fallback for Windows or pipes/non-TTY environments
        for char in text:
            print(char, end="", flush=True)
            time.sleep(delay)
    print()


def show_intro():
    """Display the opening screen."""
    console.clear()
    console.print()
    console.print(Panel(
        "[bold cyan]P R I O R[/bold cyan]\n\n"
        "[dim]Your brain makes the same probability mistake\n"
        "in hospitals, courtrooms, casinos, and airports.\n\n"
        "This is a game about that mistake.[/dim]",
        box=box.DOUBLE,
        padding=(1, 4),
    ))
    console.print()


def show_mode_selection():
    """Prompt the player to choose a mode. Returns 'simple' or 'expert'."""
    console.print("[bold]Choose your mode:[/bold]\n")
    console.print("  [cyan]1[/cyan]  Intuition Mode  —  Yes / No decisions, no maths required")
    console.print("  [cyan]2[/cyan]  Expert Mode     —  Enter exact probabilities, see the numbers\n")
    return _get_mode_choice()


def _get_mode_choice():
    """
    Recursively prompt until the player enters '1' or '2'.

    Using recursion here instead of a while-loop is a clean way to
    handle invalid input: each bad entry simply triggers a new call.
    """
    choice = input("  Enter 1 or 2: ").strip()
    if choice == "1":
        return "simple"
    if choice == "2":
        return "expert"
    console.print("  [red]Please enter 1 or 2.[/red]")
    return _get_mode_choice()


def show_round_header(round_num, total, scenario):
    """Display the header for each round."""
    console.print()
    console.print(Rule(
        f"[dim]Round {round_num} of {total}  ·  {scenario['title']}[/dim]",
        style="dim"
    ))
    bias_display = scenario["bias_type"].replace("_", " ").title()
    console.print(f"[dim]Bias category: {bias_display}[/dim]\n")


def show_story(scenario):
    """Display the scenario story."""
    console.print(Panel(
        scenario["story"],
        title="[bold]Case[/bold]",
        box=box.ROUNDED,
        padding=(0, 2),
    ))
    console.print()


def get_simple_answer(scenario):
    """Prompt yes/no and return the cleaned input. Uses recursion for validation."""
    console.print(f"[bold]{scenario['simple_question']}[/bold]\n")
    return _read_yes_no("  Your answer (yes / no): ")


def _read_yes_no(prompt):
    """
    Recursively prompt until a valid yes/no answer is received.
    Returns "yes" or "no".
    """
    raw = input(prompt).strip().lower()
    if raw in ("yes", "y"):
        return "yes"
    if raw in ("no", "n"):
        return "no"
    console.print("  [red]Please type yes or no.[/red]")
    return _read_yes_no(prompt)


def get_expert_answer(scenario):
    """Prompt for a numerical answer. Uses recursion for validation."""
    console.print(f"[bold]{scenario['expert_question']}[/bold]\n")
    return _read_number("  Your answer: ")


def _read_number(prompt):
    """
    Recursively prompt until a valid float is entered.
    Returns the float value.
    """
    raw = input(prompt).strip()
    try:
        return float(raw)
    except ValueError:
        console.print("  [red]Please enter a number.[/red]")
        return _read_number(prompt)


def show_reveal(scenario, user_answer, correct, mode):
    """Display the reveal panel after an answer."""
    console.print()
    time.sleep(0.4)

    verdict = "[bold green]CORRECT[/bold green]" if correct else "[bold red]INCORRECT[/bold red]"

    if mode == "simple":
        answer_display = f"Correct answer: [bold]{scenario['simple_answer'].upper()}[/bold]"
    else:
        answer_display = (
            f"Correct answer: [bold]{scenario['expert_answer']}%[/bold]"
            f"   |   Your answer: {user_answer}%"
        )

    console.print(Panel(
        f"{verdict}\n\n"
        f"{answer_display}\n\n"
        f"[bold]The Trap:[/bold] {scenario['trap']}\n\n"
        f"[bold]Why:[/bold] {scenario['explanation']}",
        title="[bold]Reveal[/bold]",
        box=box.ROUNDED,
        style="dim",
        padding=(0, 2),
    ))


def show_real_case(scenario):
    """Display the real-world case and common mistake."""
    console.print(f"\n[dim][bold]Real world:[/bold] {scenario['real_case']}[/dim]")
    console.print(f"[dim][bold]Common mistake:[/bold] {scenario['common_mistake']}[/dim]")


def show_score_update(score, earned):
    """Brief score update line."""
    console.print(f"\n  [cyan]+{earned} pts[/cyan]   Total: [bold]{score}[/bold]")


def show_achievement(achievement_key):
    """Display a newly unlocked achievement notification."""
    from achievements import ACHIEVEMENTS
    a = ACHIEVEMENTS.get(achievement_key)
    if a:
        console.print(
            f"\n  {a['icon']} [bold yellow]Achievement unlocked:[/bold yellow] "
            f"[bold]{a['name']}[/bold] — {a['desc']}"
        )


def show_game_over():
    """Transition screen before the report."""
    console.print()
    console.print(Rule(style="cyan"))
    slow_print("\n  Analysing your decisions...", delay=0.04)
    time.sleep(1)


def ask_yes_no(prompt):
    """Generic yes/no prompt. Returns True for yes."""
    return _read_yes_no(f"\n  {prompt} (yes / no): ") == "yes"


def show_narrative_event(event, player_name):
    """
    Display a narrative easter egg in the terminal.

    Deliberately slow and unsettling — long pauses, character-by-character
    printing, no colour for the narrator voice (just dim white on black).
    """
    import time
    from rich.text import Text

    console.print()
    time.sleep(0.8)

    for speaker, text in event["lines"]:
        if not speaker and not text:
            time.sleep(0.5)
            continue

        if speaker:
            # Virtual player speaks — show their name dimly, then their words
            vp_color = {
                "HAYASHI": "#c80028",
                "CHEN":    "#c9a227",
                "REYES":   "#4da860",
            }.get(speaker, "white")
            console.print(f"  [{vp_color} dim]{speaker}[/{vp_color} dim]", end="  ")
            time.sleep(0.3)
            slow_print(text, delay=0.045)
        else:
            # Narrator — dim, centred, deliberately cold
            console.print(f"  [dim]{text}[/dim]")
            time.sleep(0.25)

    time.sleep(0.6)


def show_virtual_player_votes_simple(votes, scenario):
    """Display virtual player yes/no votes in the terminal (shown after reveal)."""
    console.print("\n[dim]What the others chose:[/dim]")
    from virtual_players import VIRTUAL_PLAYERS
    for vp in VIRTUAL_PLAYERS:
        vote = votes[vp.id].upper()
        correct = votes[vp.id] == scenario["simple_answer"]
        mark = "[green]✓[/green]" if correct else "[red]✗[/red]"
        console.print(f"  [{vp.color} dim]{vp.name}[/{vp.color} dim]  {vote}  {mark}")


def show_virtual_player_votes_expert(votes, scenario):
    """Display virtual player numerical guesses in the terminal (shown after reveal)."""
    console.print("\n[dim]What the others guessed:[/dim]")
    from virtual_players import VIRTUAL_PLAYERS, VirtualPlayer
    from game_engine import GameEngine
    engine = GameEngine()
    for vp in VIRTUAL_PLAYERS:
        guess = votes[vp.id]
        _, pts = engine.evaluate_expert(guess, scenario)
        mark = "[green]✓[/green]" if pts > 0 else "[red]✗[/red]"
        console.print(f"  [{vp.color} dim]{vp.name}[/{vp.color} dim]  {guess}%  {mark}")
