import unittest

from updownguess import Guess

class TestGuess(unittest.TestCase):

    def setUp(self):
        self.g1 = Guess()

    def tearDown(self):
        pass

    def testGuess(self):
        self.assertEqual(self.g1.guess(101), "input 1 ~ 100")
        self.assertEqual(self.g1.guess("str"), "input integer")
        self.assertEqual(self.g1.guess(""), "input integer")

        self.g1.randomnumber = 50
        self.assertEqual(self.g1.guess(60), "Down")
        self.assertEqual(self.g1.guess(40), "Up")
        self.assertEqual(self.g1.guess(50), "Correct!")

    def testDisplayGuessed(self):
        self.g1.guess(30)
        self.assertEqual(self.g1.displayGuessed(), "30 ")
        self.g1.guess(50)
        self.assertEqual(self.g1.displayGuessed(), "30 50 ")
        self.g1.guess(20)
        self.assertEqual(self.g1.displayGuessed(), "20 30 50 ")

    def testDecrease(self):
        self.g1.randomnumber = 60
        self.g1.guess(20)
        self.g1.decrease()
        self.assertEqual(self.g1.numTry, 4)
        self.g1.guess(60)
        self.assertEqual(self.g1.numTry, 4)

if __name__ == '__main__':
    unittest.main()