from unittest import TestCase
import ex3

class TestChild2(TestCase):
    def test_Parant(self):
        self.assertEqual(ex3.Parent.house, ex3.child1.__class__.house)
