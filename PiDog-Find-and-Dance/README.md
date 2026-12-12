# PiDog Find-and-Dance

**John Nguyen | Applied AI & Robotics | ITAI-2374**

Two SunFounder PiDog V2 robots, **Luna** and **Rover**, combine voice commands, camera and sound cues, ultrasonic distance checks, and Wi-Fi coordination to find each other and share a dance routine.

**Evidence status:** The supplied writeup records classroom work on November 16-18, 2026. It reports working individual features and short dance runs. A full uninterrupted find-and-dance run and full-length duet remained on its checklist. Original robot source is pending recovery; the only executable code currently included is a newly prepared analysis of the writeup's reported results.

## Problem

Move beyond remote-controlled kit behaviors: give a dog a goal such as "Luna, find Rover, he's wearing pink" and let it use available senses and reusable skills to approach the other dog, exchange messages, and coordinate an activity. Real room acoustics, low camera height, unequal hardware, and limited local model performance made the physical task harder than the simulator suggested.

## Approach

- **Voice:** Local name detection precedes cloud streaming transcription with Deepgram Nova-3. Aura provides speech; recorded stock phrases reduce delay. Vosk and espeak are the documented offline fallbacks.
- **Commands:** Python handles quick commands, counts, directions, durations, and routing into behaviors.
- **Search:** Code scans for the target color, calls the other dog, votes on sound direction, and approaches a visual target while monitoring distance. The latest classroom version moved search decisions into code.
- **Local LLM:** `llama3.2:1b` supports language, trick creation, and choices after arrival. Earlier experiments asked 3-4B models to select search actions.
- **Skills and validation:** Bounded skill calls centralize robot actions. The writeup reports allowlists, checked arguments, a 40-call budget, and sonar stops at 25 cm during walking.
- **Coordination:** Newline-delimited JSON over TCP, port 8765, supports calls, dance invitations, checked dance lessons, learned tricks, and STOP propagation.

[Architecture and design evolution](docs/ARCHITECTURE.md) explain why the final classroom design differs from the earlier LLM-led plan.

## What worked on the robots

| Capability | Source-reported observation | Limit |
| --- | --- | --- |
| Voice and quick commands | Working on both dogs; streaming text about 0.6 s after speech ends | Noise and hardware differences affect reliability; timings are approximate |
| Find the other dog | Luna found Rover using camera, sound, and signaling | Around 1-2 minutes; no measured physical-trial success rate provided |
| Dance teaching | A 19-section routine was sent, checked, and saved over Wi-Fi | Short performances of about 4-10 seconds; full-length duet pending |
| Trick teaching | A six-move "spin" was sent and saved across a reboot | Running the saved trick was still listed as a follow-up |
| Stop | Named voice command or head tap stopped activity and notified the peer | This is reported behavior, not an independently verified safety certification |

On November 18, green false positives led to a pink marker for Rover. Full-resolution image searching addressed a small-target detection limit. An early-arrival fix was written but not yet retested. Rover's sound-direction sensor remained faulty. General recovery behaviors were disabled after causing circular searches on the real dogs.

## Results worth examining

![Standalone simulator recovery comparison](results/recovery_comparison.svg)

The writeup's **standalone simulator comparison**, with 480 searches per condition, reports:

| Condition | Found | False "found" claims |
| --- | ---: | ---: |
| Baseline code | 295 / 480 | 58 |
| General recoveries in code | 353 / 480 | 27 |

This is a 12.08 percentage-point increase in reported finds and a 53.45% reduction in the count of false claims. **These are simulated results. The recoveries did not help on the physical robots and were switched off.** A separate integrated-loop experiment has different counts and is documented separately.

Earlier constrained-action tests reported 189/189 valid actions. That measures action validity, not navigation success. A small four-start simulator comparison reported `llama3.2:3b` improving from 0/4 to 4/4 finds with a blackboard and three options. The 1B model later selected option A in 23/24 position-balanced decision trials, which helped explain why LLM-led searches circled.

[Full results, source pages, and limitations](results/README.md).

## How to run what is included

Requires **Python 3.10+**; no external packages, PiDog hardware, cloud keys, model downloads, or external data are needed.

From the repository root:

```bash
python Robotics-ITAI2374/PiDog-Find-and-Dance/code/analyze_results.py
```

Or from this project folder:

```bash
python code/analyze_results.py
```

The script reads the committed CSV files and regenerates `results/analysis_summary.md`, `results/metrics.json`, `results/recovery_comparison.svg`, and `results/decision_comparison.svg`. It validates count ranges before calculating rates. The charts and summaries reproduce reported data; they are not new simulator runs.

## Design pseudocode

[Read the design pseudocode](docs/PSEUDOCODE.md) for startup, voice routing, search, validated skills, STOP handling, peer messages, and dance teaching. It is reconstructed from the writeup, with untested fixes and design assumptions identified. It is explanatory and cannot be run as robot software.

## Original robot software

The writeup identifies its source directory as `experiments/llm_dogs/`, with a simulator, real-dog backend, deployment script, calibration utility, skill library, and tests. Those files were not embedded in the supplied PDF and have not been recovered. Original dependency versions and executable commands cannot be established from the writeup alone. Hardware setup instructions will be added after source recovery and verification.

## Data and access

[Data_Access.md](data/Data_Access.md) describes the committed transcriptions, exact source pages, missing raw logs, privacy boundaries, and third-party dependencies. No student audio, credentials, raw camera captures, music, or model weights are included.

## My contribution

The writeup explicitly credits John for voice, command routing and behaviors, the LLM decision loop, the skill library and safety checks, and communications. Other components are listed without individual credits and are not claimed as solely John's work here. [Contribution record](docs/CONTRIBUTIONS.md).

## What I learned and next steps

The most useful result was architectural: code gave fast, predictable handling of decisions that could be written as rules; local LLMs were more useful for language and creative tasks. Simulator improvements were insufficient evidence for a hardware rollout.

Next steps are to recover the original code, retest the early-arrival fix in five unchanged physical trials, measure sound-direction agreement, address Rover's ear hardware, and record an uninterrupted demonstration. A sentence-embedding intent classifier was proposed for varied command phrasing; it was not implemented or evaluated in the supplied record.

## Source and preparation

Project evidence: *PiDog Find-and-Dance Plan*, dated November 16, 2026, with updates through November 18, pp. 1-19. Pages 20-31 contain presentation slides. Documentation and the included analysis script were prepared with AI assistance on December 10, 2026. No original robot runtime was reconstructed or represented as recovered work.
