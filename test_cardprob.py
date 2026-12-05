import unittest
from fractions import Fraction
from cardprob import deck, probability, exactly_k

class TestCardProb(unittest.TestCase):
    def test_deck(self): self.assertEqual(len(set(deck())),52)
    def test_ace(self): self.assertEqual(probability(deck(),rank='Ace'),Fraction(1,13))
    def test_intersection(self): self.assertEqual(probability(deck(),rank='Ace',suit='Hearts'),Fraction(1,52))
    def test_removal(self):
        d=deck(); d.remove(('Ace','Hearts')); self.assertEqual(probability(d,rank='Ace'),Fraction(3,51))
    def test_empty(self):
        with self.assertRaises(ValueError): probability([])
    def test_hypergeom(self): self.assertEqual(exactly_k(52,4,2,2),Fraction(1,221))
    def test_impossible(self): self.assertEqual(exactly_k(52,4,2,3),0)
    def test_sum(self): self.assertEqual(sum(exactly_k(52,4,5,k) for k in range(6)),1)
    def test_suit(self): self.assertEqual(probability(deck(),suit='Hearts'),Fraction(1,4))
    def test_zero_draws(self): self.assertEqual(exactly_k(0,0,0,0),1)
    def test_invalid_rank(self):
        with self.assertRaises(ValueError): probability(deck(),rank='Joker')
    def test_small_population(self):
        self.assertEqual([exactly_k(4,2,2,k) for k in range(3)],[Fraction(1,6),Fraction(2,3),Fraction(1,6)])
