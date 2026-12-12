# Included analysis verification

Verified December 10, 2026, for this portfolio package:

- The documented Python command ran without external packages.
- Running the script from an unrelated working directory also succeeded.
- Regenerated files matched committed outputs byte for byte.
- The standalone success-rate gain was 12.0833 percentage points.
- The standalone false-claim count reduction was 53.4483%.
- A missing/unreadable model result remained null instead of being treated as zero.
- An input containing more successes than trials was rejected.
- Relative documentation links resolved to existing files.

This verifies the new results-analysis script and packaging only. No original robot tests, simulator trials, or hardware demonstrations were run. The original implementation's historical 70+ passing tests are reported in the writeup and have not been independently rerun.

To regenerate the outputs from the repository root:

```bash
python Robotics-ITAI2374/PiDog-Find-and-Dance/code/analyze_results.py
```
