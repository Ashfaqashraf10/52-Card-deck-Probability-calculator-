"""Exact educational probabilities for a standard deck without replacement."""
from fractions import Fraction
from math import comb
RANKS = ('Ace', *map(str, range(2,11)), 'Jack','Queen','King')
SUITS = ('Hearts','Diamonds','Clubs','Spades')

def deck():
    return [(rank,suit) for suit in SUITS for rank in RANKS]

def probability(cards, *, rank=None, suit=None):
    """Exact probability of a rank and/or suit from a nonempty deck."""
    cards = list(cards)
    if not cards: raise ValueError('Empty deck')
    if rank is not None and rank not in RANKS: raise ValueError('Unknown rank')
    if suit is not None and suit not in SUITS: raise ValueError('Unknown suit')
    return Fraction(sum((rank is None or r == rank) and (suit is None or s == suit) for r,s in cards),len(cards))

def exactly_k(population, successes, draws, k):
    """Hypergeometric probability of exactly k successes without replacement."""
    if not 0 <= successes <= population or not 0 <= draws <= population or k < 0:
        raise ValueError('Invalid population, successes, draws or k')
    if k > min(successes,draws) or draws-k > population-successes: return Fraction(0)
    return Fraction(comb(successes,k)*comb(population-successes,draws-k),comb(population,draws))
