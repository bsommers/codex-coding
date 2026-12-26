# legacy-retrofit

From the distribution root, use a fresh demo directory.

```sh
cp -R examples/legacy-retrofit demo
codex-harness retrofit demo --apply
codex-harness verify --project demo
```

Expect structure to pass. Confirm total([]) returns zero and map a characterization test.

To establish the first behavior gate, add a characterization test in the disposable copy. Review the expected values with the application owner.

```sh
cd demo
cat > test_legacy.py <<'PY'
import unittest
from legacy import total

class Totals(unittest.TestCase):
    def test_observed_values(self):
        self.assertEqual(total([]), 0)
        self.assertEqual(total([1, -2]), -1)
PY
python3 -m unittest test_legacy
```

Replace the pending command in .harness/config.toml with `command = ["python3", "-m", "unittest", "test_legacy"]`. Set required to true. Run `codex-harness baseline`, then `codex-harness verify --milestone M03`. Both should report two passing behavior assertions through the characterization check. Keep the original baseline evidence for comparison.
