import sys

if __name__ == "__main__":
    score_list = []
    print("=== Player Score Analytics ===")
    if len(sys.argv) == 1:
        print("No scores provided. Usage: python3 ft_score_analytics.py"
              " <score1> <score2> ...")
    else:
        try:
            for arg in sys.argv[1:]:
                score_list.append(int(arg))
        except ValueError:
            print("Scores has to be integers")
            quit()
        print("Scores processed: [", end="")
        for score in score_list:
            print(f"{score}, ", end="")
        print("]")
        print(f"Total players: {len(sys.argv) - 1}")
        print(f"Total score: {sum(score_list)}")
        print(f"Average score: {sum(score_list) / (len(sys.argv) - 1)}")
        print(f"High score: {max(score_list)}")
        print(f"Low score {min(score_list)}")
        print(f"Score range: {max(score_list) - min(score_list)}")
