# SYS · System design decisions

Behaviour that no single discipline owns - protection strategies, modes, and anything where hardware, firmware and the operator each carry part of the answer.

Numbering is `SYS-nn`, unique across the project and never reused. Format, and how to add one: [README](README.md). Parts, prices and status: [`../bom/BOM.md`](../bom/BOM.md).

| # | Decision |
|---|---|
| **SYS-01** | Layered over-discharge protection, not a cutoff module |
| **SYS-02** | Five phases, paced by learning; Phase 1 is foundation, not driving |
| **SYS-03** | Conventional systems engineering: one physical hierarchy, logical and physical views at each level |
| **SYS-04** | Downstream trace: each repository keeps its software requirements in `docs/requirements.md`, each link written once, read back by the checker |
| **SYS-05** | The RT-Node owns what is real-time, moves an actuator or must work without Linux; the Linux-Node only asks |

---

## SYS-01 · Layered over-discharge protection, not a cutoff module

*Formerly HD-08.*

**Decision.** No hardware low-voltage disconnect. Protection is: the pack's own internal PCB,
then STM32 sensing, then graceful shutdown in software.

**Why.** A hard cutoff on the compute rail is worse than none - yanking 5 V from a running
Linux board mid-write is exactly the corruption the two-rail split exists to prevent. Hard
cutoff is only safe on the drive branch.

**XH-M609 modules were rejected**: their operating range starts at 12 V, and a 3S pack sits
below that for most of its discharge curve; they also draw <1.5 W continuously (~135 mA), which
would flatten the pack they are meant to protect.

**The buzzer alarm was cancelled** once the battery arrived in spec: the Hiwonder pack is hard
cased with a 2-pin discharge lead and a barrel charge jack and **has no balance connector**, so
a balance-lead alarm cannot be fitted. Charging over two wires implies an internal protection
PCB, which is the backstop the buzzer would have been.

**Consequence.** Per-cell voltage is permanently unobservable on this pack. Pack-level V and I
is the whole available signal. Capacity is known - 6000 mAh - so coulomb counting has its
denominator from day one.

---

## SYS-02 · Five phases, paced by learning; Phase 1 is foundation, not driving

**Decision.** The project is built in five phases - **Foundation, Drive, Platform, Perception, Autonomy** -
each with a goal and exit criteria, owned by [`../system/phases.md`](../system/phases.md). Phase 1 is
the assembled vehicle, a CAN flash bootloader with a minimal STM32 app, a
minimal FRDM image, and the repository structure. It drives nothing and contains no control loops.

**Why.** The first plan had two buckets, "Phase 1" and "later", and everything that was not wiring was
later. That hides the real order of dependency: the bus contract has to exist before either side of it, and
the means of updating the MCU has to exist before the MCU runs anything worth updating. The project exists
to learn C++, Rust, Embedded Linux, Yocto, Zephyr, CAN, secure boot and OTA, so the order is chosen for what each
step makes learnable, and no phase has a date.

**Consequence.** The drawing marks each sub-system with the phase it **first exists in**, which moved some of
its earlier tags: Software Update (504) is Phase 1 because the FBL is its first form, Operator Interface (402)
and External Connectivity (403) are Phase 2, Cybersecurity (502) is Phase 3, and perception and
localization (301, 302) are Phase 4 with planning (303) in Phase 5. Phase 1's repositories, and the `SW-` entries
that settle the matrix and the flash protocol, are listed in the phase plan.

---

## SYS-03 · Conventional systems engineering: one physical hierarchy, logical and physical views at each level

**Decision (2026-10-11).** NEXUS is defined with the conventional concepts of systems engineering and uses their terms:
ISO/IEC/IEEE 15288:2023, ISO/IEC/IEEE 42010:2022, SEBoK, the NASA Systems Engineering Handbook (SP-2016-6105 Rev 2), the
SysML relations and the Automotive SPICE 4.0 V as orientation. It claims conformance with none of them; the method file says
what is taken from each and what is NEXUS's own. The method is
[`../system/method.md`](../system/method.md).

- The hierarchy is the **physical breakdown**. The vehicle is the first system of interest, and each system element becomes
  one in turn (recursion), until a bought part, a hardware element drawn here, or a software element, which is handed over.
  Element IDs are hierarchical (`Nexus-Physical-01-04` inside `Nexus-Physical-01`), and a node is decomposed into all its
  elements, hardware and software. Requirements are allocated to elements, never to repositories: which repository
  implements which software element is configuration management, a table in the enabling system.
- At each level the architecture has a **logical view** and a **physical view** of the same system, related by
  **allocation**. The components of the logical architecture are logical components, not levels of the hierarchy.
- A requirement is **allocated** to an element as it is, or **derived** into new requirements where the architecture adds
  something. Requirements trace to functions and are allocated to physical elements. Every requirement has a verification.
- **IDs name their view**: logical components are `Nexus-Logical-DNN`, physical elements `Nexus-Physical-NN`. The logical
  components were `Nexus-SubSys-DNN` until this decision and keep their numbers (`Nexus-SubSys-504` is `Nexus-Logical-504`),
  so no ID is reused. "Logic" was rejected as the prefix: it already names the 5 V logic branch and the LOGIC switch (MEC-06),
  and "sub-system" is the usual word for a physical breakdown, which is the confusion this decision removes.
- **The levels carry the common names** of NASA, SEBoK and ASPICE, since ISO 15288 names none: the vehicle is the
  **system**, its system elements are **subsystems**, and the elements inside a subsystem are **components**. The requirement
  folders are `system/`, `subsystems/` and `components/<subsystem>/`.
- Requirements are Markdown, one file per system of interest or element, validated by `tools/check-requirements.py`.

**Why.**

- **The standards already answer this**, and a home-made method would have to rediscover the same answers. A first draft did:
  it stacked the logical architecture above the physical one as two levels, which made a 1:1 pair such as 401 and the CAN
  bus look like two systems, and needed a "merge" rule to undo it. As two views of one level, they are simply one allocation.
- Allocating requirements to the domains HW, SW and SYS gives no root and no tree. Domain stays a property of a leaf.
- The hand-over at the software element matches the automotive split (ASPICE SYS to SWE) and keeps this repository free of code.
- Markdown rather than YAML as the source: the PR is where this is reviewed, and a Markdown block reads and diffs there
  while the checker gives the same link guarantees.

**Consequence.** The physical view is drawn ([`../system/physical-architecture.md`](../system/physical-architecture.md)); the
Phase 1 allocation and the Phase 1 requirements follow it ([`../requirements/`](../requirements/README.md)): the vehicle
as a black box, the enabling system beside it, the system elements, and the elements inside each node, handed over to their repositories.

---

## SYS-04 · Downstream trace: software requirements live in their repository, each link is written once

**Decision (2026-12-24).** Answers open question 4 of [`../system/method.md`](../system/method.md#open-questions-of-the-method).

- **The split stays by level, as SYS-03 has it.** This repository holds the requirements down to the software elements.
  The repository that implements an element, per the configuration table of
  [`Nexus-Enabling`](../requirements/system/Nexus-Enabling.md), holds the software requirements derived from them.
- **One file per repository, `docs/requirements.md`**, for all the elements it implements, one block per software
  requirement. The format is owned by
  [`../requirements/README.md`](../requirements/README.md#software-requirements-in-their-repository), the writing rules by
  [`../requirements/rules.md`](../requirements/rules.md).
- **IDs are `<prefix>-SWR-nnn`**, one prefix per repository, in the configuration table. Numbers are never reused.
- **Each link is written once, in the child.** A software requirement names its parents in `Derived-from`, and the part of
  its repository that realises it in `Allocated-to`. No table lists the parents, their topics or their children: the
  checker generates that view.
- **Read back, never copied in.** `tools/check-requirements.py --downstream <repository>=<path>` reads
  `docs/requirements.md` from a local clone, checks it and prints the coverage of each element. It writes nothing:
  `TRACE.md` and the traceability page stay built from this repository alone.

**Why.**

- **All software requirements here** would put design detail into this repository, against section 5 of the rules, and make
  each one trail its code in a second repository and a second PR. **All requirements in the repositories** would lose the
  one source of what the node must do.
- **A link written on both sides drifts.** The first form of the two STM32 files, a coverage table with a column for the
  derived requirements, held each link twice, and copied the parent list from here. The levels of this repository already
  work from `Derived-from` alone, with the tree generated.
- **`Allocated-to` keeps its meaning**, what one level down meets the requirement: here an element, there a path in the
  repository. `Realised-by` is not used there: it would always read `SW`.
- **One requirement may serve two elements.** Code shared by the bootloader and the FBL-Updater, such as an image CRC, gets
  one software requirement with a parent in each, rather than two copies.

**Rejected.**

- **The coverage generated into each repository, or into `TRACE.md`.** Either is a copy that goes stale at the other
  side's next commit.
- **A requirements tool** (Doorstop, sphinx-needs, ReqIF exchange): a second format and toolchain for some tens of
  requirements, where the checker already parses this one.
- **Reading the repositories through the GitHub API.** It brings network access and tokens into the checker; the clones
  are on the bench machine.

**Consequences.**

- `docs/requirements.md` read alone does not show what is still to derive. The checker, run from here, does.
- `Nexus-STM32-FBL` and `Nexus-STM32-App` take the format first. The Linux image, the flashing client, the heartbeat
  program and the test applications follow, each getting its prefix when its repository gets its `docs/requirements.md`.
- Each repository's `CLAUDE.md` says where its software requirements are and links the format.
- Left open in the method: which tag of a repository is checked (question 2), whether a test passed (question 5), a software
  requirement that comes from a decision and has no parent (question 7), and the check in CI (question 9). Until question 7
  is answered, `Derived-from` is mandatory.

**To confirm.** The format has not carried a real software requirement yet; the first ones written may change it.

---

## SYS-05 · The RT-Node owns what is real-time, moves an actuator or must work without Linux; the Linux-Node only asks

**Decision (2026-12-27).** A function goes to the **RT-Node** if it has a hard deadline, if it moves an actuator, or if it must still work when Linux does not.
Each other function goes to the **Linux-Node**. For the driving vehicle, from Phase 2:

| The vehicle has to | RT-Node | Linux-Node | Functions (`Nexus-Logical-`) |
|---|---|---|---|
| Follow a requested speed and curvature | Kinematics, control loops, limits | Sends one motion request at a fixed rate | 203-F02 to F04, 201, 202 |
| Obey one source at a time | Takes motion requests from the Linux-Node only | Arbitrates manual, teleop and later autonomous requests | 203-F01 |
| Stop when the commands stop | Times out the request and stops by itself | Times out each source | 501-F03, 203-F06 |
| Manage its modes | **Owns the state machine**, can refuse a request | Asks for a mode | 501-F01 |
| Stop in an emergency | Executes the stop | Can request it | 501-F02 |
| Report its motion | Measured speed, commanded steering angle | Pose, integrated from them | 203-F05, F07 |
| Protect the pack | Measures it, stops the drive, warns | Shuts Linux down cleanly | 101-F06, 501-F05 |
| Be driven from a remote station | - | The link, the session, the operator's input | 402-F03, 403 |
| Explain each stop and fault | Sends a fault code with its reason | Adds the time, stores it | 503-F02, F03 |

**Why.**

- **A crash of Linux can then only stop the vehicle**, never move it.
- It is the automotive split of the platform, high-level compute against real-time control, applied function by function.

**Rejected.**

- **The mode state machine on the Linux-Node.** The node that can crash would decide whether the vehicle may move.
- **The arbitration on the RT-Node.** Its inputs come from the network and later from planning, which are on the Linux side.

**Consequences.**

- **The time-out on the RT-Node is the last line of defence in software.** SW1 stays the one in hardware.
- The Linux-Node's share is split into applications in [SW-26](SW-Software-Decisions.md).
- The vehicle requirements of Phase 2, and those of the two nodes, are still to be written, and follow this table.

**To confirm.**

- The time-outs and the rate of the motion request, with the Phase 2 requirements.
- The steering angle is the commanded one, since the servo is driven by PWM and reports nothing back.
