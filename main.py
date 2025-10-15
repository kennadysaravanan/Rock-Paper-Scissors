# This file is used for testing your code.
# You can modify this file to test different scenarios.

from RPS_game import play, quincy, mrugesh, kris, abbey, random_player
from RPS import player

# Test against each bot
print("=" * 40)
print("Testing against Quincy")
print("=" * 40)
play(player, quincy, 1000)

print("\n" + "=" * 40)
print("Testing against Mrugesh")
print("=" * 40)
play(player, mrugesh, 1000)

print("\n" + "=" * 40)
print("Testing against Kris")
print("=" * 40)
play(player, kris, 1000)

print("\n" + "=" * 40)
print("Testing against Abbey")
print("=" * 40)
play(player, abbey, 1000)

print("\n" + "=" * 40)
print("Testing against Random Player")
print("=" * 40)
play(player, random_player, 1000)

# Uncomment the line below to run unit tests automatically
# from test_module import test_player
# test_player()
