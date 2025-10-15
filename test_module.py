import unittest
from RPS_game import play, quincy, mrugesh, kris, abbey
from RPS import player


class UnitTests(unittest.TestCase):
    print()

    def test_player_vs_quincy(self):
        print("Testing against Quincy...")
        result = play(player, quincy, 1000) >= 60
        self.assertTrue(
            result,
            'Expected player to defeat quincy at least 60% of the time.')

    def test_player_vs_abbey(self):
        print("Testing against Abbey...")
        result = play(player, abbey, 1000) >= 60
        self.assertTrue(
            result,
            'Expected player to defeat abbey at least 60% of the time.')

    def test_player_vs_kris(self):
        print("Testing against Kris...")
        result = play(player, kris, 1000) >= 60
        self.assertTrue(
            result, 'Expected player to defeat kris at least 60% of the time.')

    def test_player_vs_mrugesh(self):
        print("Testing against Mrugesh...")
        result = play(player, mrugesh, 1000) >= 60
        self.assertTrue(
            result,
            'Expected player to defeat mrugesh at least 60% of the time.')


def test_player():
    """Run all unit tests"""
    suite = unittest.TestLoader().loadTestsFromTestCase(UnitTests)
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)


if __name__ == "__main__":
    test_player()
