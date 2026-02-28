if __name__ == "__main__":
    players = [
        {"name": "alice", "score": 2300, "active": True, "achievements": 5,
         "region": "north", "achievement_name": "boss_slayer"},
        {"name": "bob", "score": 1800, "active": True, "achievements": 3,
         "region": "east", "achievement_name": "level_10"},
        {"name": "charlie", "score": 2150, "active": True, "achievements": 7,
         "region": "central", "achievement_name": "level_10"},
        {"name": "diana", "score": 2050, "active": False, "achievements": 0,
         "region": "central", "achievement_name": "first_kill"},
    ]
    print("=== Game Analytics Dashboard ===")
    print()

    print("=== List Comprehension Examples ===")
    print("High scores (>2000): ", end="")
    high_scores = [p["name"] for p in players if p["score"] > 2000]
    print(high_scores)
    print("Scores doubled: ", end="")
    scores_doubled = [p["score"] * 2 for p in players]
    print(scores_doubled)
    print("Active players: ", end="")
    active_players = [p["name"] for p in players if p["active"]]
    print(active_players)
    print()

    print("=== Dict Comprehension Examples ===")
    print("Player scores: ", end="")
    player_scores = {p["name"]: p["score"] for p in players}
    print(player_scores)
    print("Score categories: ", end="")
    categories = {"high": 3, "medium": 2, "low": 1}
    score_categories = {k: v for k, v in categories.items()}
    print(score_categories)
    print("Achievement counts: ", end="")
    achievement_counts = {p["name"]: p["achievements"] for p in players}
    print(achievement_counts)
    print()

    print("=== Set Comprehension Examples ===")
    print("Unique players: ", end="")
    unique_players = {p["name"] for p in players}
    print(unique_players)
    print("Unique achievements: ", end="")
    unique_achievements = {p["achievement_name"] for p in players}
    print(unique_achievements)
    print("Active regions: ", end="")
    active_regions = {p["region"] for p in players}
    print(active_regions)
    print()

    print("=== Combined Analysis ===")
    print(f"Total players: {len(players)}")
    print(f"Total unique achievements: "
          f"{sum(p["achievements"] for p in players)}")
    print(f"Average score: {sum(p["score"] for p in players) / len(players)}")
    top_player = max(players, key=lambda p: p["score"])
    print(f"Top performer: {top_player['name']} "
          f"({top_player['score']} points, "
          f"{top_player['achievements']} achievements)")
