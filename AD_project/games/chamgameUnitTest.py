import unittest

from chamguess import *


class TestGuess(unittest.TestCase):
    def setUp(self):
        self.g1 = Guess()

    def testguess(self):
        self.assertEqual(self.g1.howMuch(1),1)
        self.assertEqual(self.g1.howMuch(4), 2)
        self.assertEqual(self.g1.howMuch(8), 3)
        self.assertEqual(self.g1.howMuch(9), 4)


        self.assertEqual(self.g1.gameCheck(['Down'],'Left', 1), "Great")
        self.assertEqual(self.g1.gameCheck(['Down','Up'], 'Left', 5), "Great")
        self.assertEqual(self.g1.gameCheck(['Down','Right','Front'], 'Left', 7), "Great")
        self.assertEqual(self.g1.gameCheck(['Down'], 'Down', 1), "Game Over")
        self.assertEqual(self.g1.gameCheck(['Up','Down'], 'Down', 5), "Game Over")

        self.g1.commandList2 = ['Down']
        self.assertEqual(self.g1.gameCheck(['Down'], 'left', 1), 'Great')
        self.assertEqual(self.g1.gameCheck(self.g1.commandList2, 'Down', 1), 'Game Over')
        self.assertEqual(self.g1.gameCheck(self.g1.commandList2, 'Up', 10), "Win")


if __name__ == '__main__':
    unittest.main()