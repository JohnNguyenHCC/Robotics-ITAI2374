# PiDog Find-and-Dance: design pseudocode

**Author: John Nguyen | Portfolio reconstruction prepared with AI assistance**

This pseudocode reconstructs the system described in *PiDog Find-and-Dance Plan*, including classroom updates through November 18, 2026. It explains the algorithms and responsibilities; it is not recovered source code, executable Python, or evidence of a new hardware test. Procedure names below are descriptive labels, not confirmed original API names.

The latest classroom design used Python for search and movement decisions. The local LLM supported language, trick creation, and choices at task boundaries. General recovery maneuvers were disabled after poor physical-robot results.

## 1. Startup and command handling

Camera initialization order matters: the writeup reports GPIO/microphone conflicts when the camera library was imported too late. Startup operations below are conceptual; they are not a verified installation sequence.

```text
CONSTANT SONAR_STOP_CM = 25
CONSTANT WALK_MONITOR_INTERVAL = approximately 30 milliseconds
CONSTANT MAX_SKILL_CALLS = 40 per user request
CONSTANT PEER_TCP_PORT = 8765

START_SYSTEM(dog_identity, peer_connection):
    import camera library before robot hardware and microphone libraries
    load this dog's calibration, name, and saved tricks/dances
    initialize hardware, local wake-name listener, and peer connection
    initialize blackboard: goal, observations, searched directions, progress
    set general_recovery_enabled = FALSE

    start independent STOP monitoring for head taps and named voice STOP
    start peer-message listener
    start normal command worker

    WHILE system is running:
        wait for this dog's wake name
        play listening chime and show listening light
        discard audio preceding the wake name
        stream the following request to Deepgram transcription
        IF streaming fails:
            use the documented record-then-send fallback
        IF configured for offline operation:
            use local Vosk transcription instead
        play end-of-listening tone

        IF request is empty, unclear, or low confidence:
            play a prerecorded clarification phrase
            CONTINUE

        IF request is a named STOP command:
            STOP_ALL(notify_peer = TRUE)
            CONTINUE

        enqueue request for normal command worker

NORMAL_COMMAND_WORKER(request):
    begin a new request with skill_call_count = 0
    parse known quick commands and behavior phrases in Python
    extract counts, directions, and durations

    IF request matches a quick command:
        submit the corresponding bounded skill through VALIDATED_SKILL
    ELSE IF request asks to find the peer:
        determine peer name and target color from the request
        FIND_PEER(peer name, target color)
    ELSE IF request asks for another implemented behavior:
        dispatch to its behavior routine
    ELSE:
        obtain a short reply from the local LLM
        speak through the shared skill layer

    mark the request complete
```

**Voice notes:** The writeup also describes interruptions by wake name, temporary voice mute, Deepgram Aura speech, prerecorded phrases, and espeak fallback. Those interaction details are summarized here rather than recreated as a full audio state machine. A behavior being routed does not establish that it was tested on hardware.

## 2. Find the other dog

For the November 18 classroom update, Rover wore pink. Earlier trials used lime/green markers. The requested or configured target color is used rather than assuming one color works in every room.

```text
FIND_PEER(peer_name, target_color):
    blackboard.goal = find peer_name
    clear observations and search history from the previous task

    WHILE request is active AND skill-call budget remains:
        IF STOP has been requested:
            RETURN stopped

        observation = VALIDATED_SKILL(scan camera for target_color)
        record factual observations and scanned directions in blackboard

        IF target is visible:
            approach_result = VALIDATED_SKILL(walk toward target_color)
            update blackboard from approach_result

            IF approach_result indicates an obstacle stop:
                stop walking
                record the obstruction
                CONTINUE searching within the remaining budget

            IF approach_result indicates possible arrival:
                IF ARRIVAL_EVIDENCE_IS_SUFFICIENT(blackboard):
                    VALIDATED_SKILL(say "Found you, <peer_name>!")
                    notify peer that the find is complete
                    peer stops its locating display
                    CHOOSE_ACTIVITY_AFTER_ARRIVAL(peer_name)
                    RETURN found
                ELSE:
                    record that arrival is unconfirmed
                    CONTINUE searching

        ELSE:
            VALIDATED_SKILL(say "<peer_name>, where are you?")
            VALIDATED_SKILL(send peer a call message)
            sound = VALIDATED_SKILL(listen for approximately 7 seconds)
            ignore unrelated human speech when identifying the peer's answer
            estimate a bearing by voting across available ear readings

            IF a usable bearing is available:
                VALIDATED_SKILL(turn toward the bearing)
                update remembered directions to account for the body turn
                scan again before approaching
                IF target is still out of view:
                    VALIDATED_SKILL(make a bounded, sonar-monitored walk
                                    toward the sound)
            ELSE:
                continue with a bounded search action from the code's
                ranked search options, within the remaining budget

        do not run the disabled general-recovery routines

    stop movement
    report that the task ended without a confirmed find
```

**Arrival limitation:** `ARRIVAL_EVIDENCE_IS_SUFFICIENT` represents the intended November 18 correction: a pink marker must have appeared sufficiently large before losing it at close range can support an arrival claim. The writeup says that correction was written but not retested. Its exact thresholds are unavailable, so this pseudocode does not invent them. A sonar obstacle reading alone must not be presented as proof that the other dog was found.

**Sound limitation:** The deployed system could turn on too little bearing evidence. Requiring three agreeing readings was a proposed next test, not a confirmed deployed feature. Rover's faulty direction sensor also meant symmetric sound-guided search was not demonstrated reliably.

## 3. Shared skills, walking, and STOP

The skill layer is the boundary between a requested action and the hardware. Commands originating from a person, the LLM, or a peer must use the same validation path. The exact implementation and concurrency mechanisms cannot be recovered from the PDF.

```text
VALIDATED_SKILL(skill_name, arguments):
    IF STOP is active:
        reject normal action
    IF skill_name is not on the allowlist:
        reject unknown skill
    IF arguments are missing, extra, incorrectly typed, or out of range:
        reject invalid arguments
    IF current request has used MAX_SKILL_CALLS:
        stop movement and end the request

    increment current request's skill-call count
    execute the approved skill using the appropriate backend
    RETURN factual observations, status, and measurements

WALK_TOWARD_TARGET(target_color):
    start one continuous walk rather than repeatedly restarting the gait

    WHILE walk is active:
        check STOP and sonar at approximately WALK_MONITOR_INTERVAL
        check target position at the camera update cadence

        IF STOP is requested:
            stop legs immediately
            RETURN stopped
        IF sonar distance is at or below SONAR_STOP_CM:
            stop legs
            RETURN obstacle_stop
        IF target drifts out of view:
            stop legs
            RETURN target_lost_with_recent_observations
        IF target observation meets the approach-completion condition:
            stop legs
            RETURN possible_arrival_with_observations

        steer the continuous walk toward the observed target

STOP_ALL(notify_peer):
    latch STOP so normal actions cannot restart immediately
    interrupt current walking, dancing, and music
    stop local motion and cancel queued normal actions
    IF notify_peer:
        send STOP to peer, independently of normal LLM reasoning
    require a new explicitly handled request before normal activity resumes
```

**Design detail:** Latching STOP and canceling queued actions express the intended precedence of STOP in this reconstruction; the writeup does not expose the original queue or latch implementation. STOP must be handled independently of a blocking walk or speech operation and cannot wait for the normal action budget or an LLM response.

The writeup states that only one dog walks at a time. Distributed enforcement is not specified, so a reliable cross-dog walking lock is not claimed here. Sonar checks during walking also do not establish obstacle coverage while turning or looking sideways.

## 4. Calls and peer messages

```text
PEER_MESSAGE_RECEIVED(json_line):
    parse the message kind and sender from the JSON line

    IF kind is STOP:
        STOP_ALL(notify_peer = FALSE)
        RETURN                         # do not bounce STOP back forever

    IF kind is call:
        queue a locating response:
            say "Over here!"
            make sharp ticks for approximately 5 seconds
            bark intermittently
            sit and wave a paw for up to approximately 30 seconds
        execute response actions through the shared skill layer

    ELSE IF kind is dance_invite:
        let the local decision routine accept or decline
        reply with acceptance and whether the named dance is known

    ELSE IF kind is dance_lesson:
        VALIDATE_AND_SAVE_LESSON(message)

    ELSE IF kind is dance:
        queue the saved dance for the requested shared start time

    ELSE IF kind is teach:
        validate the named trick against allowed moves and bounds
        save an accepted trick and acknowledge it

    ELSE IF kind is another recognized command:
        route its requested action through normal validation
    ELSE:
        reject the unsupported message kind
```

Messages were newline-delimited JSON over TCP, using `from` and `kind`. These fields identify a claimed sender; they are not an authentication mechanism. The richer versioned handshake and HELLO/HEARTBEAT design were not built. A received command path being described here does not imply every peer-command behavior was physically tested.

## 5. Teach and perform a dance

```text
CHOOSE_ACTIVITY_AFTER_ARRIVAL(peer_name):
    offer bounded choices such as dance invitation, report, or happy dance
    ask the local LLM to choose among the offered activities
    execute an accepted choice through the shared skill layer

TEACH_AND_DANCE(peer_name, routine):
    send dance_invite to peer
    wait for a reply while STOP remains active

    IF peer declines OR cannot be reached:
        report the outcome
        RETURN

    IF peer does not know the routine:
        send dance_lesson containing the routine as data
        wait for dance_learned acknowledgment
        IF acknowledgment does not arrive:
            report the incomplete transfer
            RETURN

    choose a shared future start_at timestamp
    send dance message with routine identity and start_at
    schedule local performance for the same start_at
    let one dog play the music
    perform the routine through validated skills
    mirror the peer routine where required for facing choreography
    allow STOP to interrupt movement and music at any time

VALIDATE_AND_SAVE_LESSON(message):
    inspect every routine section and its move arguments
    IF a section contains an unknown move or invalid value:
        reject the lesson
        RETURN

    save the accepted lesson under the dog's persistent configuration
    acknowledge that the lesson was learned
```

The writeup reports a 19-section class routine transferred successfully. This is different from the maximum eight moves allowed in a simple preset `dance(steps)` call; it should not be collapsed into one oversized preset call. The full class routine used a separate performance path. Shared timestamps require synchronized clocks, and the source provides no measured full-duet timing error. Only short physical dance runs were documented.

## 6. Validation plan for a future implementation

These are suggested checks for code recovered or written later, not tests executed against this pseudocode:

| Scenario | Expected behavior |
| --- | --- |
| Unknown skill or extra argument | Reject before touching hardware |
| Request exceeds its skill-call budget | End the request and stop movement |
| Head tap during walk, speech, or dance | Stop independently of normal action processing |
| Peer sends STOP | Stop locally without an endless STOP exchange |
| Sonar reports 25 cm or less during a walk | Stop without claiming the peer has been found |
| Target is lost while approaching | Stop and retain observations for arrival checking |
| Invalid section in a transferred lesson | Reject the lesson before saving or performing it |
| Peer cannot be reached | Report failure rather than claim a completed transfer |
| Recovery routines improve simulation | Retest on hardware before enabling them |

## Source map

- Voice and responsibility split: source pp. 3-4 and 14-15.
- Shared skills, validation, budgets, and stop behavior: pp. 4-6.
- Search and physical-room observations: pp. 8-10 and 13-14.
- Peer messages, persistence, and timing: pp. 15-16.
- Contributions, observed status, and remaining work: pp. 17-19.

**Submission note:** Pseudocode documents the design, but does not meet the assignment's requirement for executable project source. The separate `code/analyze_results.py` is executable results-analysis support code; it is not the robot-control implementation.
