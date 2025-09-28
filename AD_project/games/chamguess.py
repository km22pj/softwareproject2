from random import sample
from cham import *
commandList1 = ['Up', 'Down', 'Left', 'Right', 'Front']

class Guess:

    def howMuch(self, stage):
        if 1 <= stage <= 3:
            return 1
        elif 4 <= stage <= 6:
            return 2
        elif 7 <= stage <= 8:
            return 3
        else:
            return 4

    def getCommand(self, stage):
        return sample(commandList1, stage)

    def gameCheck(self, commandList2, myCommand, stage):
        if myCommand in commandList2:
            return 'Game Over'
        else:
            if stage == 10:
                return 'Win'
            else:
                return 'Great'