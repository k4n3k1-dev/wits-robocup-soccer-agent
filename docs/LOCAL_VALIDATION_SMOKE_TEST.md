# Local validation smoke test

A fresh smoke test was run while assembling this repository using the supplied Soccer Agent Challenge SDK 0.1.0 on the current Linux environment.

| Controller | Matches | Decisions | Mean decision time | Slowest decision | Exceptions | Deadline overruns | Missing actions | Non-finite values | Status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| v42 lead-two research candidate | 1 | 200 | 0.038 ms | 0.651 ms | 0 | 0 | 0 | 0 | PASSED |
| Protected v23 reference | 1 | 200 | 0.033 ms | 0.394 ms | 0 | 0 | 0 | 0 | PASSED |

**Command configuration:** SDK `validate`, opponent `tactical`, seed `1001`, 200 ticks, 20 ms deadline.

This is a short integration smoke test only. It verifies that each controller can be loaded and can produce valid actions under this SDK build. It is not a competitive performance comparison and does not replace the larger historical evaluation reports.
