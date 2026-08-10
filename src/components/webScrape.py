import pybaseball
from pybaseball import get_splits, playerid_lookup

pybaseball.cache.enable()


def get_player_batting_stats(last_name: str, first_name: str):
    player_ids = playerid_lookup(last_name, first_name)

    if player_ids.empty:
        raise ValueError(f"No player found for {first_name} {last_name}")

    player = player_ids.iloc[0]

    bbref_id = player["key_bbref"]
    start_season = int(player["mlb_played_first"])
    end_season = int(player["mlb_played_last"])

    # Career stats
    career_splits = get_splits(bbref_id, year=None)
    career_totals = career_splits.loc[("Season Totals", "Career Totals")]

    # Season-by-season stats
    season_stats = []

    for season in range(start_season, end_season + 1):
        try:
            season_splits = get_splits(bbref_id, year=season)
        except (IndexError, KeyError):
            continue

        season_label = f"{season} Totals"

        if season_label not in season_splits.index.get_level_values("Split"):
            continue

        season_row = season_splits.loc[
            ("Season Totals", season_label)
        ].copy()

        season_row["Season"] = season
        season_stats.append(season_row)

    return player, career_totals, season_stats


def display_player_stats():
    # Asks the user for a player's name
    name = input("Enter a player's name: ").strip()

    # Split name into first and last name
    name_parts = name.split()
    
    # If the player's name is not in the correct format, print an error message and return
    if len(name_parts) != 2:
        print("Please enter the player's first and last name.")
        return

    first_name = " ".join(name_parts[:-1])
    last_name = name_parts[-1]

    # Gets the player's stats
    try:
        player, career_totals, season_stats = get_player_batting_stats(
            last_name,
            first_name
        )
    except ValueError as e:
        print(e)
        return
    except Exception as e:
        print(f"Error retrieving player stats: {e}")
        return

    display_columns = [
        "G",
        "PA",
        "AB",
        "R",
        "H",
        "HR",
        "RBI",
        "BB",
        "SO",
        "BA",
        "OBP",
        "SLG",
        "OPS",
    ]

    print(
        f"\n{player['name_first'].title()} "
        f"{player['name_last'].title()}"
    )

    print(
        f"MLBAM ID: {int(player['key_mlbam'])} | "
        f"Baseball Reference ID: {player['key_bbref']}"
    )

    print("\nCareer Totals")
    print(career_totals[display_columns].to_string())

    print("\nSeason-by-Season")
    for season_row in season_stats:
        season = int(season_row["Season"])

        print(f"\n{season}")
        print(season_row[display_columns].to_string())


if __name__ == "__main__":
    display_player_stats()