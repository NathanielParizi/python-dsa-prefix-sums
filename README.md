# Prefix sums in Python

Count contiguous subarrays with the target sum using prefix frequencies.

## Worked test case

```python
import unittest
from solution import count_subarrays

class Example(unittest.TestCase):
    def test_example(self):
        self.assertEqual(count_subarrays([1, -1, 1], 1), 3)
```

## Big O complexity

Expected O(n) time and O(n) space.

## Run the tests

```sh
python3 -m unittest -v
```
