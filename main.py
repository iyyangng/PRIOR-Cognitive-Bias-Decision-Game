# main.py
# Terminal entry point for PRIOR: Cognitive Bias Decision Game.
#
# Imports all classes from their modules — no game logic lives here.
# This file only orchestrates: set up → run rounds → show results.

from scenarios import get_all_scenarios
from player import Player
from game_engine import GameEngine
from achievements import AchievementTracker
from virtual_players import VIRTUAL_PLAYERS, get_taunts, get_simple_votes, get_expert_votes
from events import check_events
from display import (
    console, show_intro, show_mode_selection, show_round_header,
    show_story, get_simple_answer, get_expert_answer, show_reveal,
    show_real_case, show_score_update, show_achievement, show_game_over,
    ask_yes_no, show_narrative_event,
    show_virtual_player_votes_simple, show_virtual_player_votes_expert,
)
from report import generate_report, save_report
from toolkit import display_toolkit, save_toolkit


def run_game():
    """Main game loop: introduction → rounds → report."""

    # ── Setup ─────────────────────────────────────────────────────────────────
    show_intro()
    name = input("  Enter your name: ").strip() or "Player"
    console.print()
    mode = show_mode_selection()

    engine   = GameEngine()
    player   = Player(name, mode)
    tracker  = AchievementTracker()
    selected = engine.select_scenarios(get_all_scenarios())

    # game_state tracks counters used by narrative event triggers.
    # wager_system=False tells events.py that wager-based events should
    # not fire in the terminal version (there is no betting mechanic here).
    game_state   = {
        "wrong_streak":   0,
        "correct_streak": 0,
        "max_bet_losses": 0,
        "wager_system":   False,
    }
    fired_events = set()

    console.print(f"\n  Starting game — {engine.rounds} rounds, {mode} mode.\n")

    # ── Introduce virtual opponents ───────────────────────────────────────────
    console.print("[bold]Your opponents this session:[/bold]")
    for vp in VIRTUAL_PLAYERS:
        console.print(
            f"  [{vp.color}]{vp.name}[/{vp.color}] "
            f"[dim]— {vp.style}: {vp.desc}[/dim]"
        )
    console.print()
    input("  Press Enter to begin...")

    # ── Round loop ────────────────────────────────────────────────────────────
    for i, scenario in enumerate(selected, 1):
        is_final = (i == len(selected))

        show_round_header(i, engine.rounds, scenario)
        show_story(scenario)

        # Pre-compute votes now — before the player answers —
        # but do NOT show them yet. They are revealed after the answer.
        if mode == "simple":
            votes = get_simple_votes(scenario)
        else:
            votes = get_expert_votes(scenario)

        # ── Show scenario-aware taunts (not votes) ────────────────────────
        taunts = get_taunts(scenario)
        console.print("[dim]Opponents:[/dim]")
        for vp in VIRTUAL_PLAYERS:
            c, nm, t = vp.color, vp.name, taunts[vp.id]
            console.print(f"  [{c} dim]{nm}[/{c} dim]  [dim italic]\"{t}\"[/dim italic]")
        console.print()

        # ── Get player's answer ───────────────────────────────────────────
        if mode == "simple":
            user_answer = get_simple_answer(scenario)
            correct, points = engine.evaluate_simple(user_answer, scenario)
        else:
            user_answer = get_expert_answer(scenario)
            correct, points = engine.evaluate_expert(user_answer, scenario)

        # ── Update game state counters ────────────────────────────────────
        if correct:
            game_state["wrong_streak"]   = 0
            game_state["correct_streak"] = game_state.get("correct_streak", 0) + 1
        else:
            game_state["wrong_streak"]   += 1
            game_state["correct_streak"] = 0

        # ── Record answer and check narrative events ──────────────────────
        player.record_answer(scenario, user_answer, correct, points)

        triggered = check_events(
            scenario, user_answer, correct, player, game_state, fired_events
        )

        # ── Reveal ───────────────────────────────────────────────────────
        show_reveal(scenario, user_answer, correct, mode)
        show_score_update(player.score, points)

        # Show virtual players' choices only after the player has committed
        if mode == "simple":
            show_virtual_player_votes_simple(votes, scenario)
        else:
            show_virtual_player_votes_expert(votes, scenario)

        show_real_case(scenario)

        # ── Narrative events (easter eggs) ────────────────────────────────
        for event in triggered:
            show_narrative_event(event, player.name)

        # ── Achievements ──────────────────────────────────────────────────
        round_result = {
            "correct":   correct,
            "points":    points,
            "bias_type": scenario["bias_type"],
            "wager":     0,
            "final":     is_final,
        }
        for key in tracker.check(player, round_result):
            show_achievement(key)

        if not is_final:
            input("\n  Press Enter for the next round...")

    # ── Post-game ─────────────────────────────────────────────────────────────
    show_game_over()
    generate_report(player, console)

    if ask_yes_no("View the Cognitive Bias Decision Toolkit?"):
        display_toolkit(console)
        if ask_yes_no("Save toolkit to a text file?"):
            fname = save_toolkit(player.name)
            console.print(f"\n  [green]Saved:[/green] {fname}")

    if ask_yes_no("Save your full report as a JSON file?"):
        fname = save_report(player)
        console.print(f"\n  [green]Saved:[/green] {fname}")

    console.print("\n  [dim]Thanks for playing PRIOR.[/dim]\n")


if __name__ == "__main__":
    run_game()
