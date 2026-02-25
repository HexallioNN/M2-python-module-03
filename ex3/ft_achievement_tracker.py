if __name__ == "__main__":
    alice = {"first_kill", "level_10", "treasure_hunter", "speed_demon"}
    bob = {"first_kill", "level_10", "boss_slayer", "collector"}
    charlie = {"level_10", "treasure_hunter", "boss_slayer", "speed_demon",
               "perfectionist"}
    print("=== Achievement Tracker System ===")
    print()
    print(f"Player alice achievements: {alice}")
    print(f"Player bob achievements: {bob}")
    print(f"Player charlie achievements: {charlie}")
    print()
    print("=== Achievement Analytics ===")

    all = alice.union(bob)
    all = all.union(charlie)

    print(f"All unique achievements: {all}")
    print(f"Total unique achievements: {len(all)}")
    print()

    common = alice.intersection(bob)
    common = common.intersection(charlie)
    a = alice.difference(bob)
    a = a.difference(charlie)
    b = bob.difference(alice)
    b = b.difference(charlie)
    c = charlie.difference(bob)
    c = c.difference(alice)
    rare = a.union(b).union(c)

    print(f"Common to all players: {common}")
    print(f"Rare achievements (1 player): {rare}")
    print()

    alice_bob_c = alice.intersection(bob)
    alice_bob_r = alice.difference(bob)
    bob_alice_r = bob.difference(alice)

    print(f"Alice vs Bob common: {alice_bob_c}")
    print(f"Alice unique: {alice_bob_r}")
    print(f"Bob unique: {bob_alice_r}")
