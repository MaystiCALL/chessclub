# === Stage 24: Недельный отчёт ===
# Project: ChessClub
from datetime import date


def build_weekly_report(players, games, report_from, report_to):
    """Produce a weekly textual report for players and their games.

    Args:
        players: iterable of player-like objects (name, rating, club, join_date).
        games: iterable of game-like objects (white, black, result, date).
        report_from: start date of the report week.
        report_to: end date of the report week.

    Returns:
        A single string containing the formatted report.
    """
    from_week = report_from
    to_week = report_to
    lines = []
    lines.append("Chess Club Weekly Report")
    lines.append("Week: %s to %s" % (from_week, to_week))
    lines.append("")
    lines.append("Players active this week:")
    lines.append("ID  NAME        CLUB      RATING  JOINED")
    lines.append("-  --------  ---------  ------  ----------")
    for idx, player in enumerate(players, start=1):
        name = getattr(player, "name", "")
        club = getattr(player, "club", "")
        rating = getattr(player, "rating", "")
        joined = getattr(player, "join_date", "")
        if isinstance(joined, date):
            joined = joined.isoformat()
        lines.append("%2d  %-10s  %-9s  %5s  %s" % (idx, name, club, rating, joined))
    lines.append("")
    lines.append("Games played this week:")
    lines.append("ID  WHITE        BLACK        RESULT  DATE")
    lines.append("-  --------  ---------  ---------  ------  ----------")
    for idx, game in enumerate(games, start=1):
        white = getattr(game, "white", "")
        black = getattr(game, "black", "")
        result = getattr(game, "result", "")
        game_date = getattr(game, "date", "")
        if isinstance(game_date, date):
            game_date = game_date.isoformat()
        lines.append("%2d  %-10s  %-10s  %-6s  %s" % (idx, white, black, result, game_date))
    lines.append("")
    lines.append("Report generated for the period above.")
    lines.append("")
    return "\n".join(lines)


def summarize_weekly_activity(players, games, report_from, report_to):
    """Summarize weekly activity per player with simple stats."""
    from_week = report_from
    to_week = report_to
    activity = {}
    for game in games:
        white = getattr(game, "white", "")
        black = getattr(game, "black", "")
        game_date = getattr(game, "date", None)
        if isinstance(game_date, date):
            if not (from_week <= game_date <= to_week):
                continue
        if white not in activity:
            activity[white] = {"games": 0, "wins": 0}
        if black not in activity:
            activity[black] = {"games": 0, "wins": 0}
        for key in (white, black):
            activity[key]["games"] += 1
        result = getattr(game, "result", "")
        if result and result[0].upper() == "W" and white:
            activity[white]["wins"] += 1
        elif result and result[0].upper() == "B" and black:
            activity[black]["wins"] += 1
    summary = []
    for name, stats in activity.items():
        total = stats["games"]
        wins = stats["wins"]
        win_rate = (wins / total * 100) if total else 0.0
        summary.append("%s: %d games, %d wins (%.1f%%)" % (name, total, wins, win_rate))
    return summary
