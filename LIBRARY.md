# CardProb library

A dependency-free, AI-assisted Python library for exact educational card probabilities. Requires Python 3.11 or newer. Licensed under MIT.

## Install from source

Clone this repository and run `python -m pip install .` from its root. The package has not been published to PyPI.

## Examples

```python
from cardprob import deck, probability, exactly_k

print(probability(deck(), rank='Ace'))  # 1/13
print(probability(deck(), rank='Ace', suit='Hearts'))  # 1/52
print(exactly_k(52, 4, 2, 2))  # 1/221
```

`probability` computes the fraction of matching cards in a nonempty iterable. `exactly_k` computes the hypergeometric probability of k successes in draws without replacement.

## Testing and contributions

Run `python -m unittest -v test_cardprob`. See CONTRIBUTING.md for how to report bugs and propose changes.
