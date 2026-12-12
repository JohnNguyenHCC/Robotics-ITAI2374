# John Nguyen | Applied AI & Robotics Portfolio

I am a game producer and technical project manager studying AI and robotics at Houston Community College. This portfolio presents my work connecting software, sensing, language models, and physical robot behavior.

**Featured project:** [PiDog Find-and-Dance](Robotics-ITAI2374/PiDog-Find-and-Dance/README.md), a two-robot demonstration using Luna and Rover, SunFounder PiDog V2 robots.

> **Portfolio preparation status:** Project documentation, design pseudocode, and a runnable analysis of reported results are included. The original robot-control source under `experiments/llm_dogs/` has not yet been recovered. This package does not yet satisfy the assignment's original project-code requirement. GitHub publication and signed-out access verification are pending.

## Skills and technologies

Python; Raspberry Pi robotics; camera and ultrasonic sensing; sound direction; local LLM evaluation; command routing; TCP/JSON messaging; speech interfaces; validation and hardware testing. The documented project used Deepgram Nova-3 and Aura, local Ollama models, and Vosk/espeak fallbacks. See the project README for the limits of the available evidence.

## Featured work

| Project | Problem and approach | Evidence |
| --- | --- | --- |
| [PiDog Find-and-Dance](Robotics-ITAI2374/PiDog-Find-and-Dance/README.md) | Coordinate two robot dogs through voice, visual and sound cues, bounded skills, and networked dance teaching | Classroom observations, simulator comparisons, and engineering lessons from the supplied writeup |
| [Reported-results analysis](Robotics-ITAI2374/PiDog-Find-and-Dance/code/analyze_results.py) | Reproduce simulator comparison tables and charts from transcribed counts | Runs locally with Python's standard library; does not run a robot or reproduce the original experiments |

## Navigate

- [Project overview and run instructions](Robotics-ITAI2374/PiDog-Find-and-Dance/README.md)
- [Design pseudocode](Robotics-ITAI2374/PiDog-Find-and-Dance/docs/PSEUDOCODE.md)
- [Architecture](Robotics-ITAI2374/PiDog-Find-and-Dance/docs/ARCHITECTURE.md)
- [Results and limitations](Robotics-ITAI2374/PiDog-Find-and-Dance/results/README.md)
- [Contribution record](Robotics-ITAI2374/PiDog-Find-and-Dance/docs/CONTRIBUTIONS.md)
- [Data access and provenance](Robotics-ITAI2374/PiDog-Find-and-Dance/data/Data_Access.md)
- [Portfolio completion checklist](PORTFOLIO_CHECKLIST.md)

## Run the included analysis

From the repository root, using Python 3.10 or later:

```bash
python Robotics-ITAI2374/PiDog-Find-and-Dance/code/analyze_results.py
```

No robot, credentials, internet connection, or external Python packages are required. This regenerates the committed summary, JSON, and SVG charts under the project's `results/` directory.

## Contact

School GitHub profile: pending confirmation. A LinkedIn URL and email can be added after John confirms which contact information should be public.

## Attribution

Project facts are drawn from John's *PiDog Find-and-Dance Plan*, dated November 16, 2026 with classroom updates through November 18. This portfolio packaging and results-analysis script were prepared with AI assistance on December 10, 2026. The original robot software is a separate body of work and is not included in this draft. Vendor libraries, model weights, music, and recorded voices are not redistributed here. No license is granted to third-party material by this repository.
