# SYS · System design decisions

Behaviour that no single discipline owns - protection strategies, modes, and anything where hardware, firmware and the operator each carry part of the answer.

Numbering is `SYS-nn`, unique across the project and never reused. Format, and how to add one: [README](README.md). Parts, prices and status: [`../bom/BOM.md`](../bom/BOM.md).

| # | Decision |
|---|---|
| **SYS-01** | Layered over-discharge protection, not a cutoff module |
| **SYS-02** | Five phases, paced by learning; Phase 1 is foundation, not driving |
| **SYS-03** | Conventional systems engineering: one physical hierarchy, logical and physical views at each level |
| **SYS-04** | *Proposed:* downstream trace, each repository keeps its software requirements in `docs/requirements.md`, read back by the checker |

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

## SYS-04 · Downstream trace: each repository keeps its software requirements in `docs/requirements.md`, read back by the checker

**Proposed (2026-12-04), not decided.** An answer to open question 4 of [`../system/method.md`](../system/method.md#open-questions-of-the-method).
It becomes a decision when it is merged; until then nothing in the repositories depends on it.

**Proposal.**

- **The split stays by level, as SYS-03 has it.** This repository holds the requirements down to the software elements.
  The repository that implements an element, per the configuration table of
  [`Nexus-Enabling`](../requirements/system/Nexus-Enabling.md), holds the software requirements derived from them. Nothing
  moves: this entry fixes how the two halves link.
- **One file per repository, `docs/requirements.md`**: one coverage section per element the repository implements, headed
  by the element ID, then one section *Software requirements* for the whole file. `Nexus-STM32-FBL` and `Nexus-STM32-App`
  already have the coverage sections.
- **A coverage table per section**, `| Parent | Topic | SWR |`: one row per requirement of the element, none missing.
  *Topic* is a short label, never the statement (Nexus-Enabling-R003 cites, it does not restate). *SWR* lists the
  software requirements derived from the row, empty until they are written. The parent's verification stays here and is
  not repeated in the table.
- **The software requirements as blocks**, all in the one section at the end, in the format of this repository's
  requirement files ([`../requirements/README.md`](../requirements/README.md#a-file)), so one parser and one set of
  writing rules serve both:

  ```markdown
  ### APP-SWR-001

  **Statement.** While running, the application shall ...

  - Derived-from: Nexus-Physical-01-06-R005
  - Verification: Test app/tests/pattern
  - Realised-by: SW
  ```

  The fields are *Statement* (EARS, [`../requirements/rules.md`](../requirements/rules.md)), *Derived-from* (one or more
  requirements of the elements of the file, from one element or from several), *Verification* (`Test` with a path in
  the repository, `Inspection`, `Analysis` or `Demo`) and *Realised-by*. No *Function*, *Allocated-to* or *Phase*: the
  parent carries them.
- **IDs are `<prefix>-SWR-nnn`**, the prefix one per repository, in a new *Prefix* column of the configuration table:
  `FBL` for `Nexus-STM32-FBL` (both of its elements), `APP` for `Nexus-STM32-App`, the others named when their
  repository is created. Numbers are never reused, as here.
- **Read back, never copied in.** `tools/check-requirements.py --downstream <repository>=<path> ...` reads
  `docs/requirements.md` from each clone named and reports. It writes nothing into this repository: `TRACE.md` and the
  traceability page stay built from this repository alone.

What the check reports, for each repository named:

| Check | On failure |
|---|---|
| A section for each element the configuration table assigns to the repository, and none for another | error |
| Each requirement of the element is a *Parent* row, and each *Parent* row is a requirement of the element | error |
| Each block: the ID's form and prefix, unique; *Derived-from* names *Parent* rows of the file; the EARS clause and one "shall" | error |
| Each block is listed in the *SWR* cell of each parent it derives from, and each *SWR* cell names existing blocks only | error |
| A `Test` verification names a path that exists in the clone | error |
| A *Parent* row with no software requirement yet | warning, listed as not derived |

**Why.**

- **The split by level is SYS-03's**, and both alternatives lose something. All of it here puts design detail into this
  repository, against rule 5 of [`../requirements/rules.md`](../requirements/rules.md), and makes every software requirement
  trail its code in a second repository and a second PR. All of it in the repositories loses the one source of what the
  node must do.
- **The format is the one this repository already uses.** One parser, one set of rules, and Markdown that diffs in the PR,
  the reason SYS-03 gives for rejecting YAML.
- **Read back rather than imported**, so facts still travel one way, out of this repository: the repositories cite, this
  repository checks, nothing is copied back.
- **One block may serve several elements.** Code shared by two elements of one repository, such as the image CRC of
  the bootloader (Nexus-Physical-01-04-R004) and of the FBL-Updater (Nexus-Physical-01-05-R003), gets one software
  requirement with both parents, listed in both rows. One block per element would repeat the text and let the copies
  drift apart. That is why the blocks sit in one section for the file, not under an element.
- **The cost to the two existing repositories is small.** Their coverage tables are already this table, less the
  *Verification* column; the *SWR* column is renamed, and the blocks are added as the design is written.

**Rejected.**

- **All software requirements here.** A software requirement changes with its code, and belongs in the same PR.
- **The downstream trace committed into `TRACE.md`.** It would copy the repositories' facts here and go stale at each of
  their commits. A joined view, if one is wanted, is generated on demand and not committed.
- **A requirements tool** (Doorstop, sphinx-needs, ReqIF exchange): a second format and toolchain for some tens of
  requirements, where the checker already parses this one.
- **Reading the repositories through the GitHub API.** It brings network access and tokens into the checker; the clones
  are on the bench machine, and CI (question 9) clones its own.

**Consequences.**

- The configuration table gains the *Prefix* column, and `tools/check-requirements.py` the `--downstream` option, reusing
  its block parser.
- `Nexus-STM32-FBL` and `Nexus-STM32-App` bring their `docs/requirements.md` to the format.
- Open question 4 is answered. Questions 2 (which tag of a repository is checked), 5 (whether a test passed) and 9 (CI)
  stay open, and this entry leaves them so: the check reads the working tree it is given, and a `Test` verification names
  a test, not its result.

**To confirm.** Nothing yet: the format is checked when the first software requirements are written against it.
