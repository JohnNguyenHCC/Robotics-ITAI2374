# Results and evidence limits

**All project measurements below were reported in the supplied writeup. They were not rerun while preparing this portfolio.** The generated analysis verifies arithmetic on the committed transcriptions only.

## Physical classroom observations

Source pp. 1-2 and 13-19, November 16-18, 2026:

- Voice and detailed quick commands worked on both robots.
- Luna found Rover using sound and camera cues, typically taking 1-2 minutes.
- A 19-section dance lesson was transferred, checked, and saved. Short runs of about 4-10 seconds were stopped by head tap.
- A six-move spin trick was taught and persisted after reboot. Executing that saved trick remained a follow-up.
- Named voice STOP and head tap reportedly stopped movement/dancing/music and informed the peer.
- A full uninterrupted find-and-dance demonstration and full-length duet remained pending.

There is no measured physical search success rate, formal stop-latency distribution, classifier accuracy, or full-duet synchronization error in the provided evidence.

## Early simulator search sample

Source p. 9; four starting positions, one run per position.

| Model | Free actions | Blackboard + three options |
| --- | ---: | ---: |
| llama3.2:3b | 0/4 | 4/4 |
| qwen2.5:3b | 0/4 | 2/4 |
| qwen3:4b | 1/4 | 3/4 |
| phi4-mini | 0/4 | Not run |

This is a small exploratory comparison. Do not present 4/4 as a production reliability estimate or a real-robot success rate.

## Action validity and option bias

Source pp. 9-10: constrained skill arguments yielded 189/189 valid actions. Valid actions can still be poor decisions. In a separate position-balanced test, the 1B model selected A in 23/24 trials. The reported letter-answer accuracy for that model was 38%; the stronger phi4-mini scored 71% in the same table. These do not establish a general benchmark beyond this project's decision set.

![Reported decision accuracy](decision_comparison.svg)

## Standalone recovery simulation

Source p. 12; 12 room types x 40 searches = 480 per condition.

| Condition | Found | False "found" |
| --- | ---: | ---: |
| Baseline code | 295 | 58 |
| Rules for each surprise | 357 | 59 |
| General recoveries in code | 353 | 27 |
| Recoveries chosen by llama3.2:3b | 336 | 19 |
| Recoveries chosen by phi4-mini | 298 | 20 |

Compared with baseline, general code recoveries increased reported finds by 58 and reduced false claims by 31. This is a 12.08 percentage-point increase in success rate and a 53.45% relative reduction in false-claim count. The source does not provide trial-level overlap or statistical analysis.

## Separate integrated-loop simulation

Source pp. 12-13: integrated search code reported 294/480 finds and 58 false claims without recovery, versus 362/480 finds and 35 false claims with recovery, at about eight seconds extra per search. These are **different experiment results**, not corrections to the standalone table.

A separate simulated "come here" experiment reported 122/420 reaches at baseline, 146/420 with recovery at 60 seconds, and 252/420 with 120 seconds. Longer time limits change the comparison. Those figures are documented here but not combined into the search charts.

## Hardware contradicted the recovery simulation

Source pp. 13-14: recovery turns sent Luna away from the target and produced circular searches. The latest classroom configuration set `options.RECOVERY = False`. Better simulator counts did not justify enabling the feature on the real dogs.

Other findings included green backgrounds mistaken for the target, a library's small-patch detection limit, an early-arrival bug, unreliable sound bearings, a broken Rover ear board, and music triggering Rover's name detector. Some fixes remained untested or undeployed.

## Reproduce this report's calculations

Run `python code/analyze_results.py` from the project directory. See [analysis_summary.md](analysis_summary.md), [metrics.json](metrics.json), and the committed CSVs. This regenerates charts and arithmetic without running the original simulator or any physical robot.

## Next validation

Recover the original implementation and logs; record exact versions and commands; repeat the same physical find task five times with unchanged settings; measure arrival correctness, elapsed time, interventions, sound-bearing agreement, and stops. Keep simulation, physical observation, and newly measured results separate.
