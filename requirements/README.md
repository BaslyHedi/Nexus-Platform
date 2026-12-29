# Requirements

The requirements of NEXUS, written to the method in [`../system/method.md`](../system/method.md) and the rules in
[rules.md](rules.md), with the terms of [glossary.md](glossary.md): **one file per system-of-interest or system element**, named
by its ID. Phase 1 is written in full, Phase 2 down to the nodes and the first three Linux applications and the gamepad gateway: 381 requirements in 28 files: 83 system, 151 subsystem, 147 component. Each
statement is in an EARS pattern.

**Checked and traced by one tool**, [`../tools/check-requirements.py`](../tools/check-requirements.py). It checks the format,
the links between levels, the trace to the drawings and the allocation table, and the mechanical writing rules, and it
generates two views that must stay in step with the files:

- [TRACE.md](TRACE.md): needs, tests, function allocation and the derivation tree, as tables;
- [renders/traceability.html](renders/traceability.html): the interactive view, opened in a browser. A canvas laid out as the
  tree, system, subsystems, components, and fitted to the window: each system is a card in its colour from the drawings,
  its requirements are bubbles, and one line joins each pair of systems with a badge for how many requirements it carries.
  Drag a card by its header to move it (positions are remembered), drag the background to pan, wheel to zoom, *Fit* to see
  everything again; *Tidy* restacks and *Reset layout* starts over. Hovering a card lights up its lines; clicking a bubble
  draws only its lineage and opens its fields. *Phase* shows one phase, or with *and earlier* everything up to it; the line
  badges count only what is shown. *Links* switches to every requirement or to none; light, dark or auto theme.

```bash
python3 tools/check-requirements.py            # fails on any problem, and when a generated view is stale
python3 tools/check-requirements.py --write    # regenerates TRACE.md and renders/traceability.html

# also checks the software requirements of the clones named, and prints what is derived from each requirement
python3 tools/check-requirements.py --downstream Nexus-STM32-FBL=<path> Nexus-STM32-App=<path>
```

## The files

One folder per level of the hierarchy, named as NASA, SEBoK and ASPICE name them; components are grouped by the subsystem
they are inside. The checker fails on a file in the wrong place.

```text
system/                           the system-of-interest (the vehicle) and the enabling system
subsystems/                       the subsystems of the vehicle (ISO 15288: its system elements)
components/Nexus-Physical-01/     the components of the RT-Node
components/Nexus-Physical-02/     the components of the Linux-Node
```

| Level | Files | What they are |
|---|---|---|
| System | [Nexus-Vehicle](system/Nexus-Vehicle.md) | The system requirements, black box: they name the vehicle and its actors, never an element |
| System | [Nexus-Enabling](system/Nexus-Enabling.md) | The **enabling system** (ISO/IEC/IEEE 15288): repositories, CI, release tags, the `kas` build, the bench PC. Not part of the vehicle, so not derived from it |
| Subsystem | [Nexus-Physical-01](subsystems/Nexus-Physical-01.md) RT-Node, [02](subsystems/Nexus-Physical-02.md) Linux-Node, [04](subsystems/Nexus-Physical-04.md) CAN bus, [05](subsystems/Nexus-Physical-05.md) power, [06](subsystems/Nexus-Physical-06.md) chassis, [07](subsystems/Nexus-Physical-07.md) rear drive, [08](subsystems/Nexus-Physical-08.md) steering | The system elements of the [physical view](../system/physical-architecture.md) that exist in Phase 1. 03 (Pi 5) and 09 (sensors) start in Phase 4 |
| Component | [01-01](components/Nexus-Physical-01/Nexus-Physical-01-01.md) MCU board, [01-02](components/Nexus-Physical-01/Nexus-Physical-01-02.md) carrier boards, [01-03](components/Nexus-Physical-01/Nexus-Physical-01-03.md) transceiver module, [01-04](components/Nexus-Physical-01/Nexus-Physical-01-04.md) bootloader, [01-05](components/Nexus-Physical-01/Nexus-Physical-01-05.md) FBL-Updater, [01-06](components/Nexus-Physical-01/Nexus-Physical-01-06.md) application, [01-07](components/Nexus-Physical-01/Nexus-Physical-01-07.md) LED stick | The elements of the RT-Node, hardware and software |
| Component | [02-01](components/Nexus-Physical-02/Nexus-Physical-02-01.md) FRDM board, [02-02](components/Nexus-Physical-02/Nexus-Physical-02-02.md) SD card, [02-03](components/Nexus-Physical-02/Nexus-Physical-02-03.md) Linux image, [02-04](components/Nexus-Physical-02/Nexus-Physical-02-04.md) vehicle gateway, [02-05](components/Nexus-Physical-02/Nexus-Physical-02-05.md) flashing client, [02-06](components/Nexus-Physical-02/Nexus-Physical-02-06.md) test applications, [02-07](components/Nexus-Physical-02/Nexus-Physical-02-07.md) motion manager, [02-08](components/Nexus-Physical-02/Nexus-Physical-02-08.md) recorder, [02-09](components/Nexus-Physical-02/Nexus-Physical-02-09.md) odometry, [02-10](components/Nexus-Physical-02/Nexus-Physical-02-10.md) supervisor, [02-11](components/Nexus-Physical-02/Nexus-Physical-02-11.md) remote gateway, [02-12](components/Nexus-Physical-02/Nexus-Physical-02-12.md) gamepad gateway | The elements of the Linux-Node, hardware and software |

**Element IDs are hierarchical**: `Nexus-Physical-01-04` is element 04 of `Nexus-Physical-01`. The local view of each node,
its elements and their connections, is in [`../system/physical-architecture.md`](../system/physical-architecture.md).

**Where the recursion stops.** The subsystems 04 to 08 state their requirements at part level, so they are leaves.
Each node is decomposed into all its elements: a bought part states what the node relies on from it; the carrier boards
state what their drawing must satisfy; a software element is handed over, and its team derives the software requirements
from the ones here.

**Requirements are allocated to elements, never to repositories.** Which repository implements which software element is
the configuration table in [Nexus-Enabling](system/Nexus-Enabling.md).

**Logical components have no file.** Requirements trace to their functions (`Function`) and are met by physical elements.
The Phase 1 allocation of functions to elements is in [`../system/physical-architecture.md`](../system/physical-architecture.md).

## A file

It opens with the **definition card** of the method (purpose and boundary, interfaces, allocated functions, modes), then
one block per requirement:

```markdown
### Nexus-Physical-01-R009

**Statement.** If a download is interrupted, then the node shall remain ready for a new download.

- Function: Nexus-Logical-504-F03
- Derived-from: Nexus-Vehicle-R014
- Allocated-to: Nexus-Physical-01-04
- Phase: 1
- Verification: Integration Nexus-Physical-01-04-R006
```

| Field | Rule | SysML |
|---|---|---|
| **ID** | `<file ID>-Rnnn`; numbers never reused | |
| **Statement** | One sentence in an EARS pattern, written to [rules.md](rules.md) | |
| **Need** | System level only: the phase-plan item it comes from, a goal, deliverable or test of [phases.md](../system/phases.md) | *trace* |
| **Function** | The `Nexus-Logical-DNN-Fnn` it concerns, one or more. A derived requirement may bring in a supporting function its parent does not name (the bus serving an update) | *trace* |
| **Derived-from** | The requirements one level up it comes from; `-` at the system level. Absent in the enabling system | *deriveReqt* |
| **Allocated-to** | The elements one level down that meet it. **Plain**: each holds requirements derived from this one. **`(as-is)`**: the element meets it unchanged and no child is written. `-`: a leaf, met here | *satisfy* |
| **Phase** | 1 to 5; never later than a parent's | |
| **Verification** | On every requirement: `Test`, `Inspection`, `Analysis` or `Demo` and the reference, or `Integration` and the children whose passing verifies it. `T1.1`-style references are the tests of [phases.md](../system/phases.md) | *verify* |
| **Realised-by** | `HW`, `SW` or `SYS` (a procedure), several allowed. Required where nothing is derived below; absent elsewhere | |
| **Decisions** | Optional; the `HW-`, `MEC-`, `SYS-` or `SW-` entries that shaped it | |

## Software requirements, in their repository

The software requirements derived from a software element are not here. They are in `docs/requirements.md` of the repository
that implements the element ([SYS-04](../decisions/SYS-System-Decisions.md)). This section owns their format; the
repositories link to it. They follow the same writing rules, [section 6](rules.md#6-software-requirements) included.

The file opens with a short introduction naming its elements, then has one block per software requirement, for all the
elements of the repository together:

```markdown
### APP-SWR-001

**Statement.** While the application runs, the LED pattern shall ...

- Derived-from: Nexus-Physical-01-06-R005
- Allocated-to: app/src/pattern.hpp
- Design: docs/led-pattern.md
- Verification: Test T1.3
```

| Field | Rule |
|---|---|
| **ID** | `<prefix>-SWR-nnn`, the prefix from the configuration table in [Nexus-Enabling](system/Nexus-Enabling.md); numbers never reused |
| **Statement** | One sentence in an EARS pattern, on one line |
| **Derived-from** | One or more requirements of the elements the repository implements. The only place the link is written |
| **Allocated-to** | The files or folders of the repository that realise it, as paths from its root; `-` until the design says |
| **Verification** | `Test` and a path in the repository or a phase test (`T1.3`), or `Inspection`, `Analysis` or `Demo` and the reference |
| **Design** | Optional; the design notes, as paths from the root of the repository |
| **Decisions** | Optional; the Nexus-Platform decisions that shaped it |

*Function*, *Phase* and *Realised-by* are not used: the parent carries the first two, and the last is always software.

`--downstream` fails on a broken link, format or rule. It only warns about a path in `Allocated-to` or `Verification` that
is not there yet, since a requirement may be written before its code and its test. It lists each element requirement with
what is derived from it, or as not derived.

## Open points

Recorded on 2026-10-11 after the Phase 1 requirements were written. Each group is a topic for its own session. The open
questions of the method itself (status, baselines, change impact) are in
[`../system/method.md`](../system/method.md#open-questions-of-the-method).

**1. Missing requirements on the STM32 update path.** No element requirement says what the bootloader does at power-up, nor how a
valid image is recognised. Both are decided since 2026-12-24 (SW-17, SW-18) and are software requirements of
`Nexus-STM32-FBL`. Whether the bootloader (Nexus-Physical-01-04) needs its own requirement on the power-up is open.

**2. Values cited but not yet fixed**, each waiting for its decision:
- the bit timing, heartbeat rate, node IDs, subjects and services: written in the CAN matrix since 2026-12-24 (deliverable 1.2, SW-14), released as `v0.1.0`. The bit timing is confirmed between the STM32 and the USB adapter (2026-12-24, SW-19);
- the LED patterns: the bootloader and application repositories. The memory map is written in `Nexus-Common` (SW-12, SW-22);
- flashing-client language, CI service, repository template: `SW-nn` entries;
- the repository names of the test applications.

**3. Assumptions to confirm on the hardware:**
- `Nexus-Vehicle-R010`: the Encoder Motor Module does not drive at power-up (HW-17, not measured);
- `Nexus-Physical-02-01-R006`: the FRDM boot switch SW1 is set to 0011;
- `Nexus-Physical-02-01-R005`: the UART console is on USB-C J11 (from the BOM; the schematic shows a CH342 debug UART, the connector not confirmed);
- `Nexus-Physical-01-01-R003`: **confirmed 2026-10-27** that the STM32H533's flash is two banks of 8 KB sectors, each erased on its own (RM0481 Rev 5); the memory map to check it against is SW-09 (2026-11-01), which uses 8 KB sectors throughout;
- `Nexus-Physical-01-01-R007`: **confirmed 2026-10-27** that PC2 is free on the board: on the MB1814 schematic it reaches only the MCU pin and CN7-35 (HW-22).

**4. Verification.** Only the harness checks have run; each `Test` waits for its bench test, and there is no field yet for a
result or its evidence (method question 5).

**5. Coverage and review:**
- 102 F4 (heat and vibration) has no requirement, for lack of a measured limit;
- Phase 1 start-up is traced to `Nexus-Logical-501-F01` as its first form;
- the checker does not yet check that a `Need` names a real deliverable, that terms are in the glossary, or combinators;
- the drawings are still marked Draft A or B, and the Phase 1 statements have been checked by the tool, not yet read through in review.

**6. Phase 2, recorded on 2026-12-27, after an independent review:**
- **Not written yet**: the own requirements of the RT-Node's application (01-06), of the Linux image (02-03) for Phase 2, of the odometry, the supervisor and the remote gateway. Until then the requirements of the nodes are allocated to them as they are. Nor are there requirements on the replay of a recording and on live diagnostic data;
- **Before the vehicle drives on the floor**: `Nexus-Physical-07-R004`, whether the motor module stops by itself, is not known, and HW-17 describes it as holding its last command. It covers three cases: a dead RT-Node, an RT-Node whose application hangs until it is reset, and a failed I2C bus. In the last one the RT-Node runs and detects the fault, and has no way to tell the module to stop. If the module keeps turning, the drive branch needs a cut-off of its own;
- `Nexus-Physical-01-R059`: the watchdog of SW-24 takes about 2 s and watches the thread of the bus only. How the control loop is watched in 0.2 s, and how long the reset and the bootloader take until the speed command is zero again, is a design question;
- **The lost link**: 0.2 s in the Linux-Node (`R020`) and 0.2 s in the RT-Node (`R036`) leave 0.1 s of the 0.5 s of `Nexus-Vehicle-R040` for the periods and the transport. At 1 m/s the vehicle travels up to 0.5 m in 0.5 s, and about 0.3 m more while it brakes;
- **The age of a request** includes the way of the time stamp to the laptop and back. Whether the Wi-Fi stays below 0.2 s often enough to drive without stops is to measure;
- `Nexus-Vehicle-R042`: 0.1 s in each node uses up the 0.2 s and leaves nothing for the wireless link. To measure;
- **The stall current**: Hiwonder gives 3.2 A for each motor, HW-13 counts with 2.3 A. Two stalled motors take 6.4 A, above the 5 A fuse of the branch, and each is above the 2.5 A peak of the driver module. `Nexus-Physical-01-R039` ends a stall after 0.5 s and the ramp of the safe stop. The fuse plan is to be looked at before the motors run under load;
- `Nexus-Vehicle-R030`: the speeds are calculated from the data of the 1:30 motors, not driven;
- `Nexus-Vehicle-R031`: whether the steering reaches 36 degrees is not measured. A radius of 0.35 m needs about 33 degrees at the inner wheel. Beyond 2 m, 15 % of the radius is less than about 0.6 degrees of wheel angle;
- `Nexus-Vehicle-R057`: 0.5 m over 5 m is a radius of 25 m, a constant steering error of only about 0.4 degrees. Whether the servo and the linkage hold that is not measured;
- **What a reset of the RT-Node forgets**: the lock after an empty pack (`Nexus-Physical-01-R047`, `R058`) and the fault mode, since the application starts in standby (`R033`). Only the pack voltage or a fault that is still present brings them back. Whether they are kept over a reset is open;
- `Nexus-Physical-01-R057`: with the I2C bus failed, the RT-Node has no encoder values and cannot tell whether a wheel still turns when an update is requested;
- `Nexus-Physical-01-R043`: the mode patterns replace the application pattern of Phase 1 (`Nexus-Physical-01-06-R005`), which is then to be changed;
- `Nexus-Physical-01-R051`: whether the calibration values go to the NvM or to the CFG area (SW-09), and in which form;
- the Rust toolchain in the SDK (SW-34);
- the time of the recordings after a start without a network, and the Wi-Fi of the FRDM: not checked;
- after the shutdown on an empty pack the pack still feeds both nodes, so the operator has to switch off (SYS-01).
