# CardProb library
This AI-assisted extension preserves the original Main.py example and adds reusable exact arithmetic with Python's standard library.

```python
from cardprob import deck, probability, exactly_k
print(probability(deck(), rank="Ace")) # 1/13
print(exactly_k(52, 4, 2, 2)) # 1/221
```

Run tests with `python -m unittest -v test_cardprob`. Maintainer review and license selection are required before an open-source release. No adoption or external contributions are claimed.
