# Architecture

## Latest documented classroom design

```mermaid
flowchart TD
    V["Wake name and speech"] --> R["Python command router"]
    R --> S["Code search and behaviors"]
    R --> L["Local LLM: language and choices"]
    S <--> B["Blackboard: observations and goal"]
    L --> K["Validated skill calls"]
    S --> K
    K --> H["Robot hardware and sensors"]
    H --> B
    K <--> N["Peer TCP/JSON messages"]
    T["Head tap or named STOP"] --> K
```

The diagram summarizes documented responsibility, not recovered source structure. The source runtime is missing. Speech after the dog's name is sent to Deepgram in the documented cloud configuration; LLM inference stays local. Any future use of classroom recordings needs the appropriate permissions.

## Design evolution

| Stage | Search decisions | Evidence and implication |
| --- | --- | --- |
| Early free-action experiments | LLM proposes skills | Repetition and poor sequencing; constrained arguments improved validity |
| Blackboard with three options | LLM selects among generic actions | Better results in a four-start simulator sample; expensive and sensitive to option order |
| Ranked options and reflexes | Code handles obvious moves | 1B model picked A in 23/24 decision trials, making choice calls add little value |
| Latest November 18 classroom version | Search runs in code; LLM remains at task boundaries and for language | Removes LLM delay from search; original plan's claim that the LLM chooses every step is superseded |

Source pp. 3-4, 7-11, 13-15. The writeup retains historical sections, so their descriptions are not all simultaneous features of the latest design.

## Sensing and movement

Search combines a head-camera scan, target color or waving-paw cues, peer call/answer signaling, and voted sound direction. Camera tilt and full-resolution patch detection address low viewpoint and small distant markers. Green markers caused false detections; Rover's marker changed to pink in the November 18 update.

Walking is continuous, with sonar polled about every 30 ms and a stop threshold of 25 cm. This is an obstacle-stop threshold, not the arrival distance. Arrival heuristics changed during field testing; an early-arrival fix requiring a sufficiently large recent pink patch remained untested. Rotations and side-looking movements do not provide complete obstacle coverage. Demos therefore used a cleared floor and a person ready to stop activity.

## Coordination

Messages are one JSON line over TCP port 8765 with `from` and `kind`. Working categories include call/answer signaling, dance invitations and replies, lesson transfer and confirmation, learned tricks, dance start scheduling, and STOP. The richer proposed versioned envelope and HELLO/HEARTBEAT handshake were not built.

Transferred dances and tricks are checked against the receiver's allowlist and saved under `~/.config/pidog/`. A shared `start_at` timestamp requires synchronized clocks; no measured full-duet synchronization error is supplied.

## Safety boundaries reported in the writeup

- Allowlisted skills and locked, range-checked arguments; missing/extra arguments rejected.
- A 40-skill-call budget per request; preset dance sequences bounded to eight steps.
- Distance checks during walking and stop propagation to the other dog.
- Head-tap stop and named voice stop bypassing LLM reasoning.
- One walking dog at a time as a stated project rule.

These are documented controls. Their current implementation and distributed enforcement cannot be verified until source and hardware are available.

## Known hardware differences

Luna and Rover turned about 15.8 and 11.7 degrees per step respectively. Rover's sound-direction board was faulty; the writeup contains different descriptions of its constant/invalid readings, so no single fault code is asserted here. Luna's microphone was reported much noisier, and battery voltage dropped under load. These differences require per-robot calibration and realistic tests.
