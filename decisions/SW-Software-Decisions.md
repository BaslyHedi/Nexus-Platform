# SW · Software design decisions

Firmware and Linux-side decisions - RTOS choice and configuration, the CAN matrix in software,
service layout, build and OTA. Numbering is `SW-nn`, unique across the project and never reused.
Format, and how to add one: [README](README.md).

| # | Decision |
|---|---|
| **SW-01** | The flash bootloader speaks OpenCyphal, not UDS |
| **SW-02** | The FBL's Cyphal stack is written in-house, not taken from libcanard |
| **SW-03** | The FBL is written in C++17, as a freestanding subset |
| **SW-04** | The STM32 flash holds the FBL in sectors 0 to 4 and the application in sectors 5 to 11 |
| **SW-05** | The FBL uses the main SRAM only, leaves the CCM empty and does not use the FPU |
| **SW-06** | The application hands over to the FBL through the backup SRAM |
| **SW-07** | The FBL executes from the SRAM, not from the flash |
| **SW-08** | Every image carries a 64-byte version record at a fixed offset. *Offset moved to 0x400 by SW-11* |
| **SW-09** | STM32H533 flash map: FBL, CFG and NvM in bank 1, the application alone in bank 2 (256 KB), one image and no bank swap |
| **SW-10** | The FBL uses SRAM1 only and no FPU; the hand-off record is in the 2 KB backup SRAM |
| **SW-11** | The FBL still runs from the SRAM; the H533 vector table is 596 bytes, so the version record moves to 0x400 |
| **SW-12** | The STM32 memory map is written once, in a C header of the FBL's `interface/`; the linker scripts are preprocessed from it |
| **SW-13** | The STM32 reports the full version strings of the bootloader and the application as two Cyphal registers |
| **SW-14** | The CAN matrix is one YAML file in `Nexus-Common`, with a generator beside it; fixed node IDs, one for the whole STM32 node |
| **SW-15** | The nodes are the RT-Node, the Linux-Node, the Linux-Flasher and the Tester; Cyphal test messages between the first two join Phase 1 |
| **SW-16** | The bootloader reports the state of an update, and why it failed, in the status code of its heartbeat |
| **SW-17** | An image carries its length and its CRC-32 in its version record; the bootloader starts an image only when both match |
| **SW-18** | At reset the bootloader updates on a handed-over request, else starts a valid application, else stays; an update ends with a reset |
| **SW-19** | The bootloader clocks its CAN from the 24 MHz crystal, keeps the core on the internal oscillator and polls the bus |
| **SW-20** | The STM32 repositories take `Nexus-Common` as a git submodule at a tag, and generate the header in their build |
| **SW-21** | The logic of the bootloader is tested on the PC with doctest, against fakes of the hardware |
| **SW-22** | What the programs share is in one repository, `Nexus-Common`: the CAN matrix, the Cyphal stack and the STM32 contract. The application does not use the FBL's repository |
| **SW-23** | The application is written in C++17, without exceptions, RTTI and heap |
| **SW-24** | The bootloader stays after 3 starts that the application has not confirmed; it starts the independent watchdog before the application |
| **SW-25** | The messages that drive are Cyphal over CAN, like the flashing and the test messages |
| **SW-26** | Six applications on the Linux-Node; the vehicle gateway, the motion manager and the recorder come first |
| **SW-27** | The applications of the Linux-Node talk over MQTT, with a local Mosquitto broker |
| **SW-28** | Zenoh over TLS carries the link to the laptop, through our own remote gateway |
| **SW-29** | The messages between the applications, and to the laptop, are Protobuf |
| **SW-30** | systemd starts, watches and restarts the applications; D-Bus is used only to power off |
| **SW-31** | The Linux applications are built with the standard Yocto SDK, released with the image under the same tag |
| **SW-32** | `Nexus-Common` is tagged at the end of a phase; between two tags its users pin a commit |
| **SW-33** | The recorder writes MCAP files |
| **SW-34** | C++ for the vehicle gateway and the motion manager, Rust for the recorder and the remote gateway |
| **SW-35** | Three messages of our own and three commands drive the vehicle; integers with a factor and an offset on the bus, the layout in the CAN matrix |
| **SW-36** | Ten MQTT topics carry the driving messages; the mode is sent all the time, says why it is unknown, and a refused mode request is answered, not a fault |

The rest of what Phase 1 has to settle is listed in [`../system/phases.md`](../system/phases.md) under
*Decided in Phase 1*: the Zephyr board port, the
repository and CI template, and how the STM32 reports a fault to the i.MX 91. Related hardware constraints are
[HW-10](HW-Electrical-Decisions.md) (I²C pins) and [SYS-01](SYS-System-Decisions.md) (over-discharge protection).

---

## SW-01 · The flash bootloader speaks OpenCyphal, not UDS

**Updated by SW-25** (2026-12-27): the application layer, left open here, is Cyphal too.

**Updated by SW-02:** the FBL's Cyphal stack is written in-house; `libcanard` is a design reference and the fallback, not a dependency. Read the libcanard items under *Consequences* and *To confirm* against the in-house stack. The language is C++17 ([SW-03](#sw-03--the-fbl-is-written-in-c17-as-a-freestanding-subset)).

**Decision (2026-10-11).** The STM32 flash bootloader (FBL) receives its application image over
**Cyphal/CAN** (OpenCyphal v1) on the 500 kbit/s classic-CAN bus. The host sends a software-update command to
the node, and the bootloader then **pulls** the image from a file server block by block, verifies it and jumps
to it. The FBL stays **bare-metal and small**. The host side is a file server in `Nexus-Common`, which must
run on Linux so it works from the PC adapter now and from the i.MX 91 later.

**Why.**

- **The project exists to learn new ground**, and the author already knows UDS and AUTOSAR bootloaders well.
  Cyphal is a different design (publish/subscribe, node-pulled file transfer, typed data from DSDL) used in
  robotics and aviation, which is where NEXUS is heading.
- **It fits the hardware.** Cyphal/CAN runs on classic CAN, which is all the STM32F407's bxCAN and the SN65HVD230
  do. `libcanard` (C, MIT, compact) is built for exactly this kind of deeply embedded target.
- **There is a reference for the bootloader.** Zubax's Kocherga is a platform-agnostic Cyphal/DroneCAN bootloader
  library. It is read as a design reference, not adopted wholesale, so the FBL is still written here.
- Adoption data gathered 2026-10-11 (GitHub and PyPI): `libcanard` 450 stars, `pycyphal` about 7.8k downloads a month,
  against DroneCAN's roughly 68k, ArduPilot 16k stars and PX4 12.8k. It is small next to DroneCAN, and
  Kocherga's last commit is April 2024. For a two-node learning vehicle that is acceptable, since interoperability
  with other vendors' parts is not needed.

**Rejected.**

- **UDS over ISO-TP**: the automotive standard and the cheaper option, since it is familiar. Rejected because the
  familiarity is exactly why it teaches little here. It stays the fallback if Cyphal proves a poor fit.
- **DroneCAN (UAVCAN v0)**: more widely deployed and with the same pull model, but it is the legacy line that
  Cyphal replaces.
- **STM32 ROM bootloader, mcumgr/SMP, DFU**: fast to use, but none of them is a bootloader that the project writes,
  and none runs over the bus the vehicle already has.

**Consequences.**

- `Nexus-Common` ships a **Cyphal file server** as the flashing client, and the Linux side needs a Cyphal stack
  (libcanard in C, libcyphal in C++, or `pycyphal` for tooling). The language choice is still open.
- The bootloader needs a **node ID** and a fixed set of subjects and services. Its identifiers, and any ID ranges
  the application uses, are part of the CAN matrix.
- **The application layer is not decided here, and is not a Phase 1 question.** Phase 1 needs only the flashing identifiers and a heartbeat; the application layer is decided in Phase 2. Whether the vehicle's own messages (motion request, state,
  heartbeat) are also Cyphal, with the matrix as a set of DSDL types and a subject-ID table, or a plain-ID matrix
  sharing the bus, is a separate entry. Running both on one bus is possible but needs the ID ranges kept apart.
- Diagnostics (Phase 2) can use Cyphal services instead of UDS. That is also left to its own
  entry.

**To confirm.**

- That `libcanard` builds and runs cleanly on the F407 at 500 kbit/s with the bare-metal FBL's flash and RAM budget.
- That the FBL's size stays small. Kocherga's own footprint is the yardstick to compare against, and it has not been measured.
- The Cyphal services and subject names, from the specification, before the matrix is written. They were recalled
  from memory when this entry was drafted.

---

## SW-02 · The FBL's Cyphal stack is written in-house, not taken from libcanard

**Updated by SW-13** (2026-12-24): the scope also has the register services, `uavcan.register.Access` and `uavcan.register.List`. **Updated by SW-22** (2026-12-25): the stack has moved to `Nexus-Common`, and the application uses it too.

**Decision (2026-10-11).** The FBL carries its own implementation of Cyphal/CAN: the CAN identifier layout, the
tail byte, segmentation and reassembly of multi-frame transfers, the transfer CRC and transfer-ID handling, and the
serialization of the standard types it uses. **The scope is what the download needs and nothing more:** publish
`uavcan.node.Heartbeat`, serve `uavcan.node.GetInfo` and `uavcan.node.ExecuteCommand`, and act as a client of
`uavcan.file.Read`. The stack lives in its own folder and build target inside `Nexus-STM32-FBL`, with no dependency
on the rest of the bootloader. Whether it then moves out and is shared, with the App, `Nexus-Common` or the
Linux programs, is decided once the FBL works, not now. `libcanard` and Kocherga stay as design references.

**Why.**

- **The protocol is the new ground in the FBL, and a library hides it.** The bootloader mechanics (flash, vector
  table, CRC, jump) are known ground ([`phases.md`](../system/phases.md), *Learning focus*). Linking `libcanard`
  would leave the one unfamiliar part as a black box. `phases.md` already says to take the longer road where a
  library hides the protocol.
- **The scope is small enough to finish.** One node, four ports, and one reassembly session at a time. That is
  a fraction of a general-purpose stack, and it is what T1.1 and T1.2 need.
- **There is an independent implementation to check against.** The PC adapter runs `yakut` and `pycyphal` over
  SocketCAN ([HW-18](HW-Electrical-Decisions.md)), so every frame the in-house stack sends or accepts can be
  tested against a stack it shares no code with.

**Rejected.**

- **`libcanard`** (C, MIT): compact, proven and made for this kind of target. Rejected only because it does the
  part that is meant to be learned. It stays the fallback if the in-house stack proves a poor use of the phase.
- **`libcyphal`** (C++): the same reason, and it is larger.
- **A general-purpose stack written now** (many ports, many sessions, both transports): rejected because no
  second user exists yet. Generality comes with the second user, if it comes.

**Consequences.**

- **Correctness has no library behind it.** The stack is tested on the host, layer by layer, against the
  specification's examples, and on the bench against `yakut`. A download that completes is not enough evidence on
  its own: the multi-frame and error paths need their own tests.
- **The four standard `uavcan` types are serialized by hand.** They belong to the Cyphal specification, not to the
  NEXUS CAN matrix, so the rule that nothing hand-copies a matrix definition ([`phases.md`](../system/phases.md),
  *Repositories*) still holds. Any NEXUS-specific type the FBL needs comes from a `Nexus-Common` release.
- **SW-01's footprint question moves to the in-house code.** The size budget is measured on this stack, with
  Kocherga's footprint still the yardstick.
- **The Linux side's stack is still open** (SW-01). The in-house stack becomes one more candidate, which is part
  of why it is kept free of FBL dependencies.

**To confirm.**

- ~~The port IDs and type versions of the four standard types.~~ Checked against Specification v1.0, revision
  2025-05-16 (2026-10-11): Heartbeat 7509 v1.0, GetInfo 430 v1.0, ExecuteCommand 435 v1.3, file.Read 408 v1.1. The
  update command is `COMMAND_BEGIN_SOFTWARE_UPDATE` = 65533. SW-01's to-confirm on names is settled the same way.
- That the stack interoperates with `yakut` at 500 kbit/s: a full download and an interrupted one (T1.1).
- That it fits the FBL's 128 KB region (SW-04), once it is built.

---

## SW-03 · The FBL is written in C++17, as a freestanding subset

**Decision (2026-10-11).** The bootloader and its Cyphal stack ([SW-02](#sw-02--the-fbls-cyphal-stack-is-written-in-house-not-taken-from-libcanard))
are written in **C++17**, built with `arm-none-eabi-gcc`, as a freestanding subset: **no exceptions, no RTTI, no
dynamic allocation**, and no part of the standard library that allocates or pulls in I/O. **C++17 is the starting
point, not the ceiling:** a later move to C++20 is planned, made once the FBL works, as a deliberate step to learn
what the newer standard changes on a known code base. That move gets its own entry. The FBL-Updater's toolchain is
not decided here; [`phases.md`](../system/phases.md) leaves it until it is written.

**Why.**

- **C on bare metal is known ground; C++ on bare metal is not.** C++ is on the project's learning list
  ([`../CLAUDE.md`](../CLAUDE.md)). The FBL is a low-risk place to learn it: it is small, and the ST-LINK stays
  the recovery path (T1.2).
- **Cyphal maps well onto the language.** Node ID, port ID and transfer ID become distinct types, so mixing them
  up is a compile error. CRC tables are computed at compile time with `constexpr`. Buffers have a fixed capacity
  set by a template rather than a macro, with no heap.
- **The Linux side is C++ first** ([`phases.md`](../system/phases.md), *Repositories*). If the Cyphal stack is
  later shared (SW-02), it is already in the language its other users are written in.
- **C++17 is the standard MISRA C++:2023 is written for** (its title: *Guidelines for the use of C++17 in critical
  systems*). Starting on C++17 means the whole code base can sit under one published rule set, with no feature
  outside it.
- **The standard version does not change the image.** For the same source, C++17 and C++20 produce the same code;
  size and speed follow from which features are used. The choice is about how the source is written and which
  rules cover it, so starting on the more conservative standard costs nothing at run time.
- **Migrating later is a lesson in itself.** Moving a working code base to C++20 shows what each feature replaces,
  which is easier to see than starting with it.

**Rejected.**

- **C**: the default for a small bootloader and the language of `libcanard`. Rejected because it keeps the whole
  FBL on known ground.
- **C++20 from the start**: it brings `constinit` (a global that cannot be initialized at compile time becomes a
  build error), concepts, `std::span`, designated initializers and `<bit>`. Only `constinit` is more than a
  convenience, and none lets the FBL do something C++17 cannot. Rejected for now because MISRA C++:2023 would cover
  only the C++17 part of the code. It is the planned second step, not a dead end.
- **Rust**: on the learning list too, but a much larger step on a part that has to work for T1.1 and T1.2. Its
  place is on the Linux side, later.

**Consequences.**

- **The startup code has one more job.** It runs the static constructors before `main`, or the FBL has no
  non-trivial globals. Without `constinit`, that is held by discipline and checked in the map file: an empty
  `.init_array` shows nothing runs before `main`. Nothing may still be pending at the jump to the application.
- **What C++20 would give is written by hand.** A small span type of its own for buffer and length, helpers for
  byte order and bit operations, and `static_assert` on templates where a concept would state a driver's contract.
  These are the places the C++20 migration replaces, so they are kept few and easy to find.
- **Size is watched, not assumed.** A stray `std::function`, `new` or stream pulls library code into the image.
  The map file is checked and CI reports the image size on every build.
- **The coding rules are written down in `Nexus-STM32-FBL`:** MISRA C++:2023 as the reference rule set, which
  standard headers are allowed, and the compiler flags that enforce the subset.
- **Host tests are C++ too**, built for the PC from the same sources.

**To confirm.**

- That the image links with no exception-handling or RTTI support and no allocating library code, shown by the map file.
- That MISRA C++:2023 is written for C++17, as stated above. MISRA's document is not in `vendor/` and this was not checked here.
- That the image fits the FBL's 128 KB region (SW-04) with room for Phase 3's signature checking, measured once it is built.

---

## SW-04 · The STM32 flash holds the FBL in sectors 0 to 4 and the application in sectors 5 to 11

**Superseded by SW-09** (2026-11-01): written for the STM32F407, which failed (HW-22). Kept as the record.

**Decision (2026-10-11).** The STM32F407VGT6 has 1 MB of flash in one bank, in 12 sectors. The map is:

| Region | Sectors | Address range | Size |
|---|---|---|---|
| FBL | 0 to 4 (4 x 16 KB, 1 x 64 KB) | `0x08000000` to `0x0801FFFF` | 128 KB |
| Application | 5 to 11 (7 x 128 KB) | `0x08020000` to `0x080FFFFF` | 896 KB |

The FBL's vector table is at `0x08000000`. The application is linked for `0x08020000`. **No configuration (CFG) region
and no non-volatile memory (NvM) region exist yet.** Both are left open, see *Consequences*.

**Why.**

- **The FBL must be in sector 0.** At reset the core reads its stack pointer and reset vector from `0x00000000`. RM0090
  Rev 22 (section 2.4) gives three boot spaces, chosen by the BOOT pins and latched on the fourth rising SYSCLK edge after
  reset: BOOT0 low is the main flash, aliased at `0x00000000` and so starting at `0x08000000`; BOOT0 high with BOOT1 low is
  the system memory (ST's ROM bootloader, `0x1FFF0000`); both high is the embedded SRAM1. **The only boot address in the
  main flash is therefore the first sector.** The F407 has no boot-address option byte, and the dual-bank boot bit (BFB2)
  belongs to the F42x and F43x. `SYSCFG_MEMRMP` can change what is mapped at `0x00000000` after the boot, which is not a
  second boot address. A region of constants in sector 0 was proposed and dropped for this reason.
- **128 KB is room, not a measured need.** The in-house FBL is expected to fit in far less, but it is not written and
  SW-02 means no library footprint exists to compare against. Phase 3 adds signature checking and anti-rollback to the
  FBL. The application's start address is the one value every application build depends on, so it is fixed generously
  now rather than moved later.
- **The application starts on a 128 KB sector boundary.** Its first erase unit is a full sector, and the region is a
  whole number of sectors of one size.
- **The FBL region is 5 sectors.** Sector 4 is 64 KB, so the FBL-Updater erases four small sectors and one 64 KB sector
  when it rewrites the region.

**Rejected.**

- **FBL of 64 KB (sectors 0 to 3), the first proposal.** Smaller, but it gives Phase 3 no room, and moving the application
  start later breaks every application build.
- **FBL in sectors 5 to 7 (384 KB).** Reset cannot reach it, and it is far larger than the FBL needs.
- **NvM in the 16 KB sectors, with the FBL in sector 0 only (32 KB).** The small sectors minimise the erase time, but a
  32 KB FBL has no room for Phase 3.

**Consequences.**

- **The ST ROM bootloader stays available as a second recovery path.** With BOOT0 high and BOOT1 low the device boots
  from the system memory and offers USART1, USART3, CAN2 and USB DFU (RM0090 section 2.4). It is not used for updates
  (SW-01) and the vehicle's bus is CAN1, but it can reflash a device whose FBL has been lost without the ST-LINK. Its
  entry depends on the BOOT0 pin being reachable on the carrier, which is a hardware question.
- **Flash erase and program stall every flash read on this single-bank part.** Code and data in SRAM keep running, but an
  application that fetches from flash waits for the erase to finish. At 3.3 V with 32-bit programming the datasheet
  (DS8626 Rev 8, Table 40) gives a typical and maximum erase time of 250 ms and 500 ms for a 16 KB sector, 550 ms and
  1.1 s for the 64 KB sector, and 1 s and 2 s for a 128 KB sector. A word takes 16 µs typical and 100 µs at most to program. For a flash-based NvM that means **erase and
  garbage collection can only happen in a safe vehicle state** (standby or off), never while a control loop runs.
  Putting the whole control path in RAM is not a practical way around it.
- **NvM is deferred to Phase 2**, where the plan places configuration and calibration parameters. The options then are
  flash with erase only in a safe state, or an external memory on I²C (no erase, no garbage collection, needs a BOM
  item and a hardware decision). If NvM is on-chip, it is carved from the top of the application region, so only the
  application's end moves and never its start.
- **The FBL-Updater rewrites sectors 0 to 4 and the rewrite is not power-fail safe.** The erase alone takes about 1.6 s
  typical and 3.1 s at most (four 16 KB sectors and the 64 KB one). A power loss from the first erase until the new
  vector table is written leaves no valid FBL, and the ST-LINK is the recovery path, as T1.2 already says.
- **The first FBL goes on with the ST-LINK, by sector erase.** A full-chip erase would also wipe any later NvM.
- **The interface headers and `memory_map.ld` in `Nexus-STM32-FBL` carry these addresses**, and both the FBL and the
  application build take them from there.

**To confirm.**

- ~~The sector layout and addresses.~~ Checked against RM0090 Rev 22, Table 5 (2026-10-11): 4 x 16 KB from `0x08000000`,
  one 64 KB sector at `0x08010000`, 7 x 128 KB from `0x08020000`, last address `0x080FFFFF`.
- That the FBL fits the region with room for Phase 3, measured once it is built.

---

## SW-05 · The FBL uses the main SRAM only, leaves the CCM empty and does not use the FPU

**Superseded by SW-10** (2026-11-01): written for the STM32F407, which failed (HW-22). Kept as the record.

**Updated by SW-06:** the hand-off block lives in the backup SRAM, so it does not depend on the main SRAM surviving a reset. **Updated by SW-07:** the FBL's code and constants are in the SRAM too, so the 128 KB of SRAM holds the code as well as the data.

**Decision (2026-10-11).** The FBL places its stack, variables and buffers in the main SRAM at `0x20000000`. **The
64 KB core-coupled memory (CCM) at `0x10000000` is left empty.** The FBL is built without floating point
(`-mfloat-abi=soft`) and never enables the FPU.

**Why.**

- **Nothing in the FBL needs the CCM.** It reaches the CPU through the data bus only, so no DMA contention touches it,
  which makes accesses deterministic. The FBL has no timing that depends on that. The CCM stays free for data that
  does, when there is some.
- **The CCM is a poor place for anything both images share.** It is a separate region, it needs its own clock enable bit
  in `RCC_AHB1ENR`, and it is reached only by the CPU through the data bus, outside the bus matrix (RM0090 section 2.3.1), so DMA cannot use
  it and instructions are not fetched from it. The hand-off block from the application to the FBL does not live in the
  main SRAM, because RM0090 does not document it as retained across a reset (SW-06).
- **The FBL has no floating-point work.** The FPU is off after reset and the FBL leaves it so. The application
  enables it, which Zephyr does itself. The two images are never linked together, so their ABIs need not match.

**Rejected.**

- **Stack in the CCM from the start**: gains determinism the FBL does not need, and adds a second region to the linker
  script and the startup code.
- **Hard-float in the FBL**: no benefit, and a lazy-stacking cost on interrupt entry for no gain.

**Consequences.**

- `fbl.ld` describes one RAM region. The CCM is not in it.
- The hand-off block is not in the main SRAM. It lives in the backup SRAM (SW-06).

**To confirm.**

- ~~That the main SRAM survives the software reset.~~ Checked against RM0090 Rev 22 (2026-10-11): a system reset sets
  all registers to their reset values and the manual says nothing about the main SRAM, neither kept nor cleared. It
  states that Standby loses it, and a power-on reset leaves it undefined. **Only the backup domain is documented as
  surviving a system reset:** the 4 KB backup SRAM at `0x40024000` to `0x40024FFF` (cleared only by a protection level
  change from 1 to 0) and 20 RTC backup registers (80 bytes). Writing either needs the `PWREN` clock, `PWR_CR.DBP` and,
  for the SRAM, `RCC_AHB1ENR.BKPSRAMEN`. Whether the main SRAM keeps its contents across `SYSRESETREQ` on this part is
  then a measurement on the board, and the hand-off record carries a magic value and a CRC in any case.

---

## SW-06 · The application hands over to the FBL through the backup SRAM

**Superseded by SW-10** (2026-11-01): written for the STM32F407, which failed (HW-22). Kept as the record.

**Decision (2026-10-11).** When the application accepts `uavcan.node.ExecuteCommand` with
`COMMAND_BEGIN_SOFTWARE_UPDATE`, it writes a hand-off record into the **4 KB backup SRAM** (`0x40024000` to
`0x40024FFF`) and resets the device. The FBL reads the record after the reset. **The first 512 bytes of the backup SRAM
are reserved for the record**, which carries the requesting node's ID and the file path, a magic value and a CRC. The
remaining 3.5 KB is not claimed. The record's layout is written in the interface headers of `Nexus-STM32-FBL`.

**Why.**

- **It is the memory the manual documents as surviving a system reset.** RM0090 Rev 22 says a system reset resets
  registers and says nothing about the main SRAM. The backup SRAM is not affected by it, and only a protection level change
  from 1 to 0 clears it (sections 7.1.3 and 5.1.2). The main SRAM would have to be measured on the board, and the manual would still not back the result.
- **It is big enough.** The `ExecuteCommand` parameter is a path of up to 255 bytes, and the record adds the node ID, the
  magic and the CRC. The 80 bytes of the RTC backup registers cannot hold that.
- **It leaves the main SRAM free of an agreement between two images.** Neither image's linker script has to keep the other's
  block out of its `.bss`.

**Rejected.**

- **The main SRAM at a fixed address.** It probably works across a software reset, since no hardware clears it on this
  part, but the manual does not say so, and both linker scripts would have to keep the block out of reach.
- **The RTC backup registers.** Documented to survive, but 80 bytes cannot carry a file path. They stay available for a
  short flag.
- **A flag in the flash.** It costs an erase, which stalls the bus (SW-04) and wears a sector for each update.

**Consequences.**

- **Both images enable the same three things before touching the record:** the `PWR` clock (`RCC_APB1ENR.PWREN`), write
  access to the backup domain (`PWR_CR.DBP`) and the SRAM clock (`RCC_AHB1ENR.BKPSRAMEN`). The application is Zephyr, so
  how it gets there is a question for `Nexus-STM32-App`.
- **After a power-on the record is garbage unless a battery on VBAT keeps the SRAM.** The magic value and the CRC are what
  tell a real request from noise, so the FBL treats anything else as no request.
- **The FBL clears the record once it has read it**, or a later reset would repeat the update.
- **The linker scripts of both images carry the region and the section**, and the numbers are in
  `interface/linker/memory_map.ld`.

**To confirm.**

- The record layout and its size against the 512 bytes reserved.
- Whether the record also carries the node's own node ID, so that the FBL takes the ID the application had, or whether the
  ID is fixed in the CAN matrix (SW-01). When the host sends the command to an FBL that is already running, no record is
  written and the FBL takes the request directly.
- That the backup SRAM keeps its content over the reset from the application on the board.
- Whether the Discovery board's VBAT is wired to a battery or to VDD, which sets what survives a power loss.

---

## SW-07 · The FBL executes from the SRAM, not from the flash

**Updated by SW-11** (2026-11-01): the decision stands on the STM32H533; its numbers (F407 sectors, 98 vectors, 512-byte alignment) are replaced there.

**Decision (2026-10-11).** The FBL is stored in the flash sectors 0 to 4 (SW-04) and **runs from the SRAM**. A small start-up
routine and the vector table stay in the flash. At reset the routine copies the vector table, the code, the constants and the
initialised data to the SRAM, points `VTOR` at the copy in the SRAM, clears the `.bss` and calls `main`. Once `main` runs, no
instruction, constant or vector is fetched from the flash. The constructor tables, if any, are read once, before `main`.

**Why.**

- **Any read of the flash while it is being erased or programmed stalls the bus.** RM0090 Rev 22, section 3.6: "code or data
  fetches cannot be performed while a write/erase operation is ongoing". The F407 has one bank, so there is no other bank to
  read from. A sector erase takes up to 500 ms for 16 KB, 1.1 s for 64 KB and 2 s for 128 KB (SW-04).
- **A stalled FBL drops off the bus.** The FBL erases up to seven sectors of the application region, each taking up to 2 s
  (SW-04). A Cyphal node publishes its heartbeat at least every second and is considered offline after 3 s without one
  (Cyphal Specification v1.0, `uavcan.node.Heartbeat`: `MAX_PUBLICATION_PERIOD` 1 s, `OFFLINE_TIMEOUT` 3 s). A 128 KB erase
  plus one heartbeat period reaches that limit. Requests such as `GetInfo` that arrive during the erase also go unanswered.
  A full frame with a 29-bit identifier and eight data bytes is about 131 bits, so 0.26 ms at 500 kbit/s, and the bxCAN
  holds three frames per receive FIFO (RM0090), so traffic that passes the acceptance filters can overflow a FIFO in
  under 1 ms. With the code, the constants and the vector table in the SRAM, the CPU keeps running while the flash
  controller works.
- **The flash driver only reads and polls registers during the operation.** `FLASH_SR` is polled for the BSY bit. The manual
  notes that a write to `FLASH_CR` with BSY set stalls the bus, so the driver must not write it then.

**Rejected.**

- **Execute in place, with only the erase routine in the SRAM.** The interrupt entry still fetches its vector from the flash
  and the handler runs from the flash, so the first CAN interrupt during an erase stalls.
- **Execute in place and pace the transfer around each erase.** The host's file transfer is driven by the FBL's
  `file.Read` requests (SW-01), so the FBL controls when file data arrives and can erase between requests. That protects the
  file data. It was set aside because it cannot keep the heartbeat going through a single erase, and because every other flash
  read in the FBL, such as a `const` table, is a stall waiting to happen.

**Consequences.**

- **The SRAM budget includes the code.** The FBL's image, plus the 512-byte vector table copy, the `.bss` and a stack,
  must fit in the 128 KB (SW-05). The FBL is far smaller than that today.
- **The start-up routine is the only code that runs from the flash.** It is placed in its own section, `.boot_text`, so the
  linker can keep it in the flash. It must not use a function, a constant or a global that is in the copied image.
- **The vector table has to be aligned.** The F407 has 82 maskable interrupt channels (RM0090 Rev 22), so 98 entries and a
  table of 392 bytes. PM0214 Rev 10, section 4.4.4, sets the minimum `VTOR` alignment at 128 words, which is 512 bytes.
  Bit 29 of the offset selects the SRAM region, which is where the copy lives.
- **The copy is complete before `VTOR` is written.** PM0214 section 4.3.10 requires the new table's fault, NMI and enabled
  interrupt entries to be valid before it is programmed.
- **The application is not affected.** It runs from the flash, as Zephyr does by default, and reinitialises the SRAM when
  it starts. The FBL's SRAM contents do not survive the jump.
- **A debugger sees the code at its SRAM addresses.** The symbols match the running code, and the start-up routine's own
  symbols are at their flash addresses.

**To confirm.**

- ~~The vector alignment.~~ Checked against PM0214 Rev 10 (2026-10-11): 128 words, 512 bytes, for the 98 entries.
- On the board, that the FBL keeps receiving over a 128 KB sector erase.
- The time the start-up copy takes, which has not been measured.

---

## SW-08 · Every image carries a 64-byte version record at a fixed offset

**Updated by SW-11** (2026-11-01): on the STM32H533 the record is at offset `0x400`, not `0x200`. The vector table is 596 bytes there. **Updated by SW-13** (2026-12-24): the programs on the STM32 read the records and report them over the bus. **Updated by SW-17** (2026-12-24): bytes 24 to 31 of the record hold the length and the CRC of the image, 34 bytes stay reserved, and the bootloader reads the record.

**Decision (2026-10-14).** Every image of the STM32 (the FBL, the application, the FBL-Updater) carries a **64-byte version
record at offset `0x200` from the start of its flash region**, after the vector table and before the first code. For the
FBL that is `0x08000200` (SW-04). The record is plain ASCII with fixed field widths, so `strings` on the ELF or the binary
shows it, and a hex or SREC dump shows it at the same place in every image:

| Offset | Size | Content | FBL now |
|---|---|---|---|
| 0 | 3 | software type, `FBL` or `APP` | `FBL` |
| 3 | 1 | separator `_` | |
| 4 | 5 | platform name | `Nexus` |
| 9 | 1 | separator `_` | |
| 10 | 2 | platform version | `v1` |
| 12 | 1 | separator `_` | |
| 13 | 8 | software version `AA-BB-CC`: major, minor, bugfix, two digits each | `00-01-00` |
| 21 | 1 | NUL | |
| 22 | 42 | reserved, `0xFF` | |

`strings` reads `FBL_Nexus_v1_00-01-00`. **The values are written once**, in the project settings of the repository that
builds the image, and the build generates the record and the output file names from them. The build fails when a value does
not fit its field: a version part above 99, a platform name that is not 5 characters, a platform version that is not 2.
The FBL is the first image to carry the record. **The application follows the same pattern, on the application side, later.**

**Why.**

- **A tool has to read the version of an image without parsing it.** The flasher, the image tool and a person with a hex
  dump see the version of an `.srec` or a flash read-back at a known address. A version held only in the ELF's symbols or
  in a build log does not travel with the file that is flashed.
- **It cannot be the first bytes of the image.** At reset the core reads the stack pointer and the reset vector from the
  first two words of the flash (SW-04), so the vector table is first. The record goes directly after it and before the first
  code section.
- **A fixed offset, not "after the table".** The table is 392 bytes for the 98 vectors of the F407 (SW-07) and `0x200` is
  the next 512-byte boundary, the same size as the `VTOR` alignment. The offset does not move if a table changes, and it can
  be the same in the FBL and in the application, so one parser reads both.
- **Fixed widths, not a parsed string.** A reader takes the fields by offset and never scans for separators. A field that
  outgrows its width fails the build, not the parser.
- **The reserved bytes are `0xFF`, the erased state of the flash.** A later field can be written there without moving
  anything that exists.
- **Measured, 2026-10-14:** the FBL image is 772 bytes of flash, the vector table 392 bytes (`0x08000000` to `0x08000187`),
  the record at `0x08000200` to `0x0800023F`, and `strings` on the binary prints only `FBL_Nexus_v1_00-01-00`. Read back from
  the SREC by a script on the host, then from the flash of the board (To confirm, below).

**Rejected.**

- **At the very start of the image.** Not possible, see above.
- **Directly after the vector table, wherever it ends.** The application's table may not be the size of the FBL's, and
  then the two records would be at different offsets.
- **Numbers only, in binary.** Smallest, but `strings` shows nothing and a hex dump needs the layout in hand. The text costs
  21 bytes of a record that has 64.
- **A git hash or a build date in the record.** Not asked for. A build date makes two builds of the same source differ.

**Consequences.**

- **The linker scripts carry the slot.** `interface/linker/memory_map.ld` has `VERSION_OFFSET = 0x200` and
  `VERSION_SIZE = 64`; `fbl.ld` places the section `.version` there and fails the link if the record is missing, is not 64
  bytes, is not at that address, or if the vector table is larger than 512 bytes. The gap between the table and the record
  is never programmed.
- **The record is never copied to the SRAM and the FBL does not read it.** The tools do. The FBL takes the numbers it reports in
  its node info (Nexus-Physical-01-04-R012) from the same settings, at build time.
- **A reader that needs numbers converts `AA-BB-CC` itself.** The record holds text only.
- **The output files carry the same name.** The build writes `FBL_Nexus.srec` and `FBL_Nexus_v1_00-01-00.srec`, the same
  image under a plain and a versioned name.
- **The application follows later.** Its type is `APP`, its record is at `0x08020200` (SW-04), and its linker script has to
  leave the slot free. How the Zephyr build places a section there is a question for `Nexus-STM32-App`.

**To confirm.**

- ~~On the board, that the ST-LINK tools flash the SREC and that a read-back shows the record at `0x08000200`.~~ Checked on
  the STM32F4DISCOVERY (2026-10-14): OpenOCD 0.12.0 through the on-board ST-LINK/V2 flashed `FBL_Nexus.srec` by sector
  erase and verified it, and a read-back of the 64 bytes at `0x08000200` shows `FBL_Nexus_v1_00-01-00`, the NUL, then `0xFF`
  to the end of the record. The configuration and the tasks are in `tools/` and `.vscode/` of `Nexus-STM32-FBL`.
- That the Zephyr application can keep its vector table below `0x200` and place the record at `0x08020200`.
- Whether the record becomes part of the image header, which is still to be decided (the interface headers of
  `Nexus-STM32-FBL`), or stays a separate record next to it.
- Whether the FBL checks the application's record (type `APP`, same platform name and version) before it jumps to it.
- What raises the platform version from `v1`.

---

## SW-09 · STM32H533 flash map: FBL, CFG and NvM in bank 1, the application alone in bank 2 (256 KB), one image and no bank swap

**Updated by SW-12:** the numbers are written in a C header of `interface/` in `Nexus-STM32-FBL`, and `memory_map.ld` is produced from it. The map itself is unchanged.

**Decision (2026-11-01).** The STM32H533RE has 512 KB of flash in two banks of 32 sectors of 8 KB, contiguous from
`0x08000000` (RM0481 Rev 5, Table 53). One image is flashed in place and the bank swap (`SWAP_BANK`) is **not used**:

| Region | Sectors | Address range | Size | Bank |
|---|---|---|---|---|
| FBL | 0 to 15 | `0x08000000` to `0x0801FFFF` | 128 KB | 1 |
| CFG | 16 | `0x08020000` to `0x08021FFF` | 8 KB | 1 |
| NvM | 17 to 22 | `0x08022000` to `0x0802DFFF` | 48 KB | 1 |
| Reserve | 23 to 31 | `0x0802E000` to `0x0803FFFF` | 72 KB | 1 |
| Application | 32 to 63 | `0x08040000` to `0x0807FFFF` | 256 KB | 2 |

The FBL's vector table is at `0x08000000`, the default boot address. The application is linked for `0x08040000`, the
start of bank 2. **CFG** holds configuration that does not change at run time; **NvM** holds the data that does. Both
are shared between the FBL and the application. Their content and interface are not defined yet. The reserve is not
claimed: room for a larger FBL (Phase 3) or for more NvM. The numbers are in `interface/linker/memory_map.ld` of
`Nexus-STM32-FBL`. **Bank 2 holds the application and nothing else.**

**Why.**

- **The update comes from the FRDM.** An image lands on the i.MX 91 (FRDM) and goes to the STM32 over CAN, where the FBL
  flashes it in place (SW-01). The FRDM is the staging store and keeps the previous image for a rollback. A bank swap
  would put an A/B copy on the STM32 as well, and cost half of the flash for it.
- **The application gets a bank to itself.** A Zephyr application with CAN, I2C, PWM, logging and Cyphal is estimated at
  100 to 180 KB (not measured, the Zephyr environment is not built yet). 256 KB is above that. A bank swap would have capped it at about 150 KB with a 64 KB FBL, and at
  about 90 KB with the 128 KB one.
- **The boot address is configurable here** (`NSBOOTADD`, RM0481 Tables 25 and 26), unlike the F407, so the FBL is not
  forced into sector 0. It stays at `0x08000000` because that is the default: a blank or recovered chip boots without an
  option-byte change.
- **The data is in bank 1 and the application in bank 2, which is what the two banks are for.** A read of a bank stalls
  while that same bank is written or erased (RM0481 section 7.3.7). Once the application runs, nothing is fetched from
  bank 1, so a CFG or NvM erase, up to 10 ms per sector, never stalls application code, and the application needs no
  linker trick to keep its control loop out of the way. The application reads CFG and NvM from bank 1 and writes NvM
  there while its own code runs from bank 2. Only one write or erase runs at a time on the whole flash (one `BSY` flag).
- **The FBL erases and writes bank 2 while running from the SRAM** (SW-11), so the update stalls nothing it needs.
- **128 KB for the FBL is room, not a measured need.** Phase 3 adds signature checking and anti-rollback. The FBL runs
  from the SRAM (SW-11), so the flash reservation is not the SRAM budget. An oversized region costs unused flash. A start
  address moved later costs every application build, which is why the generous direction was taken.
- **Erase and write are quick.** DS14539 Rev 3, Table 50: an 8 KB sector erases in 2 ms typical and 10 ms at most, a
  128-bit word is written in 31 µs typical and 100 µs at most. The F407's 128 KB sectors took up to 2 s.

**Rejected.**

- **Dual-bank A/B with `SWAP_BANK` (layout I and layout S).** It gives updates with no downtime and a safe FBL update, but
  the application is capped at about 150 KB (64 KB FBL; about 90 KB with 128 KB), the swap needs the option-byte reload and a copy of CFG and NvM before every
  swap, and the ST-LINK tools have to know the swap state. Layout I put NvM in the inactive bank for read-while-write.
  The vehicle has a safe state for an update, so the downtime is acceptable. **The estimated application is already at the cap
  or over it.**
- **FBL of 64 KB or 32 KB.** More room for the application, less for Phase 3 and a start address that may have to move.
- **NvM in the high-cycle data area** (100 kcycles, 6 KB sectors, `0x09000000`, RM0481 section 7.3.10). It needs the
  `EDATA` option bytes set once, takes the last sectors of a bank, and cannot hold code. The NvM is plain flash with the
  endurance of program memory (10 kcycles, DS14539 Table 51) until the wear is known.
- **The application across both banks, after CFG and NvM (328 KB, `0x08020000` to `0x08071FFF`).** The first draft. It
  gives 72 KB more, but 200 KB of the application share bank 2 with NvM, so an NvM erase of up to 10 ms stalls any
  application code fetched there, and the application's linker script would have had to keep its control loop and CAN
  interrupt in the first 192 KB. Dropped for the layout above, at the cost of those 72 KB.

**Consequences.**

- **Write-protection works in groups of four sectors (32 KB)**, seen in OpenOCD's `flash info`. The FBL (16 sectors) can be
  protected alone. CFG (one sector) cannot be protected apart from the NvM sectors that share its group.
- **One `BSY` flag covers the whole flash** (RM0481 section 7.3.3). A CFG write and an NvM write, in the same bank or not,
  must not overlap, and a write to either stalls a read of its own bank.
- **The first FBL goes on with the ST-LINK, by sector erase.** A full-chip erase would also wipe CFG and NvM. Verified
  2026-11-01: flashing the FBL with ST's OpenOCD fork erased sector 0 only.
- **The FBL-Updater rewrites sectors 0 to 15 and the rewrite is still not power-fail safe.** The erase takes 16 sectors at
  2 ms typical and 10 ms at most, 32 ms typical and 160 ms at most, against about 3 s on the F407. A power loss from the
  first erase until the new vector table is written leaves no valid FBL, and the ST-LINK is the recovery path (T1.2).
- **A recovery path other than the ST-LINK is the ST ROM bootloader**, with BOOT0 high (RM0481 Table 25). Whether BOOT0 is
  reachable on the carrier is a hardware question.

**To confirm.**

- That the FBL fits 128 KB with room for Phase 3, measured once it is built (today about 2 KB, release variant).
- The application's real size, once `Nexus-STM32-App` builds.
- The NvM wear: 10 kcycles of an 8 KB sector, and how the application spreads its writes.
- The interface of CFG and NvM between the FBL and the application.

---

## SW-10 · The FBL uses SRAM1 only and no FPU; the hand-off record is in the 2 KB backup SRAM

**Updated by SW-18** (2026-12-24): the layout of the hand-off record is set.

**Decision (2026-11-01).** The FBL places its stack, variables and buffers, and its code (SW-11), in **SRAM1**, 128 KB at
`0x20000000`. SRAM2 (80 KB, with ECC) at `0x20020000` and SRAM3 (64 KB) at `0x20034000` are left to the application. The
STM32H533 has no CCM. The FBL is built without floating point (`-mfloat-abi=soft`) and never enables the FPU, which the
Cortex-M33 has and which is off after reset.

When the application accepts `uavcan.node.ExecuteCommand` with `COMMAND_BEGIN_SOFTWARE_UPDATE`, it writes a hand-off
record into the **backup SRAM**, **2 KB at `0x40036400`** with ECC, and resets the device. **The first 512 bytes are
reserved for the record**: the requesting node's ID, the file path, a magic value and a CRC. The remaining 1.5 KB is not
claimed. The record's layout is in the interface headers of `Nexus-STM32-FBL`.

**Why.**

- **The backup SRAM is the memory the manual documents as surviving a system reset.** RM0481 Rev 5, Table 43: it is
  erased with a backup domain reset, with tamper detection if configured, and **not** with a system reset, while SRAM1 to
  SRAM3 can be erased with a system reset by an option.
- **It still holds the record.** The path is up to 255 bytes and the record adds the ID, the magic and the CRC, within
  512 bytes. It is 2 KB here and was 4 KB on the F407.
- **The FBL has no floating-point work.** The application enables the FPU, which Zephyr does itself. The two images are
  never linked together.
- **SRAM2 has ECC.** A read of a word that was never written can raise an ECC error, so the FBL does not touch it.

**Rejected.** As SW-05 and SW-06 on the F407: a stack in a second region, hard-float, the main SRAM at a fixed address
for the record, the RTC backup registers, and a flag in the flash.

**Consequences.**

- Both images enable the BKPSRAM clock (`RCC_AHB1ENR.BKPRAMEN`, bit 28) and write access to the backup domain
  (`PWR_DBPCR.DBP`) before touching the record. The application is Zephyr, so how it gets there is a question for
  `Nexus-STM32-App`.
- After a power-on the record is garbage unless VBAT keeps the SRAM. The magic value and the CRC separate a request from
  noise, and the FBL clears the record once it has read it.
- The linker scripts of both images carry the region and the section, and the numbers are in `memory_map.ld`.

**To confirm.**

- That the backup SRAM keeps its content over the reset from the application, on the board.
- What the ECC does on the first read of an unwritten BKPSRAM word after a power-on, and whether the FBL has to initialise
  it first.
- What VBAT is wired to on the NUCLEO-H533RE, which sets what survives a power loss.
- The record layout against the 512 bytes reserved.

---

## SW-11 · The FBL still runs from the SRAM; the H533 vector table is 596 bytes, so the version record moves to 0x400

**Decision (2026-11-01).** SW-07 stands: the FBL is stored in the flash (SW-09) and executes from SRAM1, with a start-up
routine and the vector table in the flash, and a copy of the table in the SRAM that `VTOR` points to. The numbers change
for the STM32H533:

- The vector table has **149 entries**, 16 system and 133 interrupts (RM0481 Table 153), **596 bytes**.
- `VTOR` needs the table aligned to the next power of two, **1024 bytes**. `SCB_VTOR_TBLOFF` starts at bit 7 in
  `core_cm33.h` (CMSIS 5.9.0), so 128 bytes is the floor, and rounding up to a power of two for more than 16 interrupts
  is the rule Zephyr applies to every Cortex-M.
- **The version record (SW-08) is at offset `0x400`**, `0x08000400` for the FBL. The table no longer fits under `0x200`.
  `0x400` is the next 1 KB boundary and the `VTOR` alignment, the reasoning SW-08 used for `0x200`. The application's
  table has the same 149 entries, so it uses the same offset and one parser reads both.

**Why SW-07 stands.**

- **The stall mostly went away, but not all of it.** The application is in bank 2 (SW-09), so erasing it no longer
  stalls an FBL that fetches from bank 1. What still stalls is the FBL writing CFG or NvM, and the FBL-Updater rewriting
  the FBL's own sectors: both are bank 1, where the FBL's code is. Each erase is 2 ms typical and 10 ms at most (DS14539
  Table 50), where the F407 stalled for up to 2 s. A CAN node publishes a heartbeat at least every second (Cyphal
  Specification v1.0), so 10 ms is well within it, but the receive FIFO of the FDCAN is not yet measured against a stall
  of that length. Running from the SRAM removes the question at the cost of the start-up copy.
- **Kept by choice (Hedi, 2026-11-01), and the copy is small.** The FBL is about 2 KB today. Copying it takes well under a
  millisecond.
- **The debugger works with it on the M33.** A hardware breakpoint set at `main` in the SRAM before the start-up copy hits
  (checked 2026-11-01 with ST's OpenOCD fork), so the M4 limit that the launch configuration worked around is gone.

**Consequences.**

- The vector table copy is aligned to 1024 bytes at the start of SRAM1 and is complete before `VTOR` is written.
- `memory_map.ld` carries `VERSION_OFFSET = 0x400`, and the build checks it (`fbl.ld`).
- SW-08's own text still says `0x200`; the offset in this entry applies.

**To confirm.**

- That the FBL keeps receiving on the FDCAN over a sector erase of 10 ms, or whether SW-07 can be dropped later.
- The time the start-up copy takes, still not measured.
- The `VTOR` alignment in Arm's own reference manual, which is not in `vendor/`. It is checked in CMSIS and Zephyr.

---

## SW-12 · The STM32 memory map is written once, in a C header of the FBL's `interface/`; the linker scripts are preprocessed from it

**Updated by SW-22** (2026-12-25): the header is now `stm32/include/nexus_stm32/memory_map.h` of `Nexus-Common`, still the only place where the values are written. The template of the linker script stays in the FBL, in `linker/`.

**Decision (2026-11-15).** The addresses and sizes of the STM32 memory map (SW-09, SW-10, SW-11) are written **once**, as
plain macros in a C header of `interface/include/nexus_fbl/` in `Nexus-STM32-FBL`. The C++ code includes the header. The
linker script `memory_map.ld` is no longer written by hand: the build runs it through the C preprocessor
(`arm-none-eabi-gcc -E -P -x c`), which takes the values from the same header. The application includes the same header
and preprocesses its own linker script the same way. The values are plain hexadecimal, with no C suffix (`u`, which `ld`
rejects) and no `ld` suffix (`K`, which C rejects).

**Why.**

- **The FBL needs the size of the application region at compile time.** The progress shown on the LED stick is
  `received * 32 / size`, and a `static_assert` proves it cannot overflow 32 bits, which holds only while the region is
  under 128 MB. A linker symbol is not a compile-time constant in C++: its value is only known at the link.
- **One copy cannot drift; two copies need a check.** Three ways were weighed:
  - *The value in CMake*, passed to the compiler with `-D` and to the linker with `--defsym`. One copy, but the contract
    leaves `interface/`: `memory_map.ld` no longer shows the layout, and every consumer, the application among them, has
    to take its values from this repository's build scripts. Rejected.
  - *A C++ constant, checked against the linker script by an `ASSERT`.* An `ASSERT` only sees symbols, not a `constexpr`.
    Bridging the two needs the constant as a symbol, which takes a macro stringified into top-level `asm` with GCC 14.2
    (top-level `asm` with operands arrived in GCC 15), or a run-time check that only fails on the target. Two copies and a
    trick. Rejected.
  - *A C header, the linker script preprocessed from it.* One copy, it stays in `interface/`, the application reads it
    unchanged, and Zephyr builds its own linker scripts the same way. **Chosen** (Hedi).
- **The header was planned anyway.** `interface/README.md` already planned the memory map as a plain C header for the
  application.

**Consequences.**

- The FBL build gains a step that produces `memory_map.ld` before the link; the generated file is in the build tree, not
  committed. The `-L` order of `memory_map.ld` still applies to the generated copy.
- The linker scripts keep their `ASSERT`s, to check the layout itself: no overlap, the application inside bank 2, the
  vector table and the version record in place.
- The preprocessor reads the whole linker script: `/* */` comments are fine, apostrophes in them included (comments
  go before the quotes are read). A line starting with `#`, or an unbalanced quote outside a comment, is not.
  `arm-none-eabi-gcc` predefines no macro outside the reserved `__` names, so no word of the script is replaced by
  surprise (checked with `-dM -E` on GCC 14.2).
- `VERSION_SIZE` moves into the header too. `cmake/version.cmake` still has its own `NEXUS_RECORD_SIZE`, which is checked
  against the record at the link (`fbl.ld`); bringing it under the header is left for later.

**To confirm.**

- That the application's Zephyr build can take the header and its own preprocessed linker script without fighting
  Zephyr's linker generator. Checked when the application is linked for `0x08040000`.

---

## SW-13 · The STM32 reports the full version strings of the bootloader and the application as two Cyphal registers

**Decision (2026-12-24).** The version of an image is reported over the bus as the **full string of its version record**
(SW-08), such as `FBL_Nexus_v1_00-01-00`, up to its NUL. Two read-only registers carry it, read with
`uavcan.register.Access` 1.0 (service 384):

| Register | Content | The same in UDS |
|---|---|---|
| `nexus.version.bootloader` | The record of the bootloader region | DID `F180` |
| `nexus.version.application` | The record of the application region | DID `F181` |

- **Each program on the STM32 serves both**: the bootloader, the application and the FBL-Updater. Each reads the two records
  from the flash at offset `0x400` of their regions (SW-09, SW-11), so the answer does not depend on which one runs.
- **Type string, immutable, persistent.** Without a valid image in the application region, `nexus.version.application` is a
  string of zero length. The Cyphal *empty* value is not used for that: it means that the register does not exist.
- **`uavcan.register.List` 1.0 (service 385) is served too**, so a generic tool such as `yakut` finds the registers.
- **`uavcan.node.GetInfo` follows the standard.** Its software version is the major and minor version of the application, also
  when the bootloader answers, and zeros without a valid application.
- **The register names belong to the CAN matrix**, in `Nexus-Common`.

**Why.**

- **The node info cannot carry it.** `uavcan.node.GetInfo` has one software version, major and minor only: two builds that
  differ in the bugfix look the same, and the bootloader and the application cannot both be reported.
- **Registers are the Cyphal answer to the UDS data identifier**: a typed value read by its identifier, here a name. The
  standard reserves no register name for a software version, so the names are NEXUS's own.
- **The string is already in each image**, at a fixed offset, for this kind of reader. Nothing is written twice.

**Rejected.**

- **The optional `software_image_crc` of the node info.** It tells two builds apart, but names neither, and still covers one image.
- **The version inside the node name of the node info.** The name identifies the node and has its own character set.
- **A NEXUS service of its own.** The register interface does it, and standard tools already speak it.

**Consequences.**

- The FBL's stack serves two more services (SW-02). The answer to a version read is a multi-frame transfer on classic CAN.
- The flashing client decides the result of a download on the full string, not on major and minor.
- The application and the FBL-Updater must carry their version record, which SW-08 left for later.

**To confirm.**

- The software type of the FBL-Updater in its record. SW-08 has `FBL` and `APP` only.
- The size the two services add to the FBL.
- That `yakut` reads and lists the registers, on the bench.

---

## SW-14 · The CAN matrix is one YAML file in `Nexus-Common`, with a generator beside it; fixed node IDs, one for the whole STM32 node

**Updated by SW-35** (2026-12-27): NEXUS has types of its own now, and their fields are in the YAML file, not in DSDL files.

**Updated by SW-20** (2026-12-24): the STM32 repositories take the tag as a submodule and generate the header, instead of downloading it from the release. **Updated by SW-22** (2026-12-25): the repository, `Nexus-CAN-Utils` until then, is `Nexus-Common`; the version of the matrix is the version of the whole repository.

**Decision (2026-12-24).** The CAN matrix is written by hand once, in `matrix/nexus.yaml` of `Nexus-Common`. A Python
generator in the same repository checks it and produces the two forms that are read:

- **A C header**, for the STM32 programs and the Linux programs. It is not committed: the CI generates it and attaches it to
  the release of each tag.
- **A Markdown table**, `docs/can-matrix.md`, committed. The CI fails when it differs from the YAML file.

The values live in the YAML file only. The choices behind them:

- **Node IDs are fixed in the matrix.** The STM32 node has **one ID, shared by the bootloader, the FBL-Updater and the
  application**. The FRDM has two, one for each of its programs that is a node (SW-15). The PC tools
  share one, from the two that the standard reserves for diagnostic tools (126 and 127), so one of them uses it at a time.
- **The bit timing is in the matrix**: 16 time quanta, sample point 87.5 %, jump width 2. Both controllers reach it with a
  whole prescaler, from 24 MHz on the STM32 and 40 MHz on the i.MX 91.
- **Each node has a name**, reported in its node info: `nexus.` and the node. The standard advises a reversed Internet domain, which
  the project does not have.
- **Each service names its servers and its clients**, since the roles swap in an update.
- **The heartbeat period is the longest that the standard allows**, 1 s.
- **Phase 1 scope:** flashing, heartbeat, version and the test messages of SW-15. The messages that drive are Phase 2 (SW-01).

**Why.**

- **Each consumer reads the same numbers.** The matrix is shared by two computers, a bench PC and several languages, so it
  needs a source that belongs to none of them.
- **The generator is released with the matrix**, so one tag always names a matching pair. This repository holds no code.
- **One ID for the STM32**, because its three programs are one node on the bus and never run together. The flashing client
  follows the node through the update by that ID.
- **A header at the release** spares the consumers Python and the generator.

**Rejected.**

- **The C header as the source.** It cannot be checked for a duplicate ID or a value out of range, and it suits C and C++ only.
- **A DBC file.** It describes the signals of single frames, not Cyphal transfers and services.
- **DSDL files for the matrix.** DSDL describes data types. It joins the matrix when NEXUS has a type of its own, and it does
  not carry node IDs or rates.
- **Plug-and-play node IDs**, given out by an allocator on the bus. Two nodes do not need them, and the bootloader would depend
  on another node to start.

**Consequences.**

- **The hand-off record does not carry the ID of the STM32** (SW-10): the bootloader takes it from the matrix, as the
  application does. This closes the open question of SW-06. The record still carries the ID of the requesting node.
- The header carries the version of the matrix, so a consumer can compare it with the tag it pins and fail its build
  (Nexus-Enabling-R011).
- **The STM32 must clock its CAN from the 24 MHz crystal.** The bit tolerates an oscillator error of 0.485 %, and the internal
  oscillator (HSI) can be off by more than 1 % over temperature. The FBL starts the crystal before it uses the bus.
- The CI of `Nexus-Common` runs on GitHub Actions. The CI of the other repositories is not decided here.

**To confirm.**

- The bit timing on the bench, with the Tester on the bus. The calculation is in `docs/bus-timing.md` of `Nexus-Common`.
- How each consumer takes the header of a tag. It is decided in the repository of the consumer.

---

## SW-15 · The nodes are the RT-Node, the Linux-Node, the Linux-Flasher and the Tester; Cyphal test messages between the first two join Phase 1

**Decision (2026-12-24).** The bus has these nodes: the **RT-Node** (the STM32), the **Linux-Node** (the FRDM), the **Linux-Flasher**
(the flashing client on the FRDM) and the **Tester** (the PC). [The glossary](../requirements/glossary.md) is the one place that defines them, and the CAN matrix gives each its node ID (SW-14).
The names use "node", the word of the Cyphal standard for whatever has a node ID. The Linux-Node drives the
RT-Node. The Tester flashes the RT-Node now, and the Linux-Flasher does later.

**Six test messages** between the RT-Node and the Linux-Node are added to the matrix for Phase 1. The Linux-Node sends a readiness command, a speed and a
steering angle. The RT-Node sends back its state and the speed and the angle that it received. **The RT-Node moves nothing on them**,
and their names start with `test_`.

**The Cyphal code of the flashing client is written once**, for Linux, as a library, and moves from the Tester to the FRDM unchanged.
There it is a node of its own, the **Linux-Flasher**, with its own node ID beside the Linux-Node.

**Why.**

- **A heartbeat only shows that a node is there.** An echoed value shows that both nodes write and read the same signal, and how
  long the round trip takes.
- **Cyphal has the types already.** The speed and the angle are standard SI types (`uavcan.si.unit`). The readiness and the state are
  the types of UDRAL (`reg.udral`), the public set of the Cyphal project for drives. Each fits in one CAN frame.
- **The direction is the one of the vehicle**: the Linux-Node asks, the RT-Node acts and reports.
- **One node ID is one program.** Two programs with one ID would publish two heartbeats that contradict each other and count their
  transfers separately, so that a receiver drops valid messages as duplicates.

**Rejected.**

- **One Linux program for the heartbeat and the flashing, now.** It needs one ID only and may suit Phase 2, which the library keeps
  open. For Phase 1 the two programs stay independent.
- **The full servo or motor service of UDRAL.** It is made for one actuator with its setpoint, feedback and power, which is more
  than a bus test needs. It is a candidate for Phase 2.
- **NEXUS types of our own.** Nothing here needs one.
- **The real drive messages now.** They need time-outs, limits and the safe stop, which are Phase 2.

**Consequences.**

- **T2.3 checks the echo**, and the requirements are on the application (Nexus-Physical-01-06) and the heartbeat program
  (Nexus-Physical-02-04). An echo answers one request, so a lost message shows.
- The messages that drive are still decided in Phase 2 (SW-01), and the test messages are then removed or replaced.
- The names are used in the matrix, the requirements and the system drawings, where a node of the bus is meant. The chips, the boards and
  the flash keep their part names. The decisions before this one say "STM32 node" and "FRDM node", which mean the same.
- `yakut` listens without a node ID, so it can watch the bus while the flashing client uses the ID of the Tester. To send, it needs
  the ID, and only one of them can have it.

**To confirm.**

- The two `reg.udral` types have version 0.1, which may still change. The matrix names the commit they come from.

---

## SW-16 · The bootloader reports the state of an update, and why it failed, in the status code of its heartbeat

**Updated by SW-24** (2026-12-25): one more code from 16 on, `start_failed`. It is set again at each reset while the starts stay unconfirmed.

**Decision (2026-12-24).** The heartbeat of the bootloader carries the state of the update in its **vendor-specific status code**, the
8-bit field that Cyphal leaves free. Codes below 16 are states: idle, erasing, receiving, checking. **Codes from 16 on are the
reason of a failed update**, and stay until the next software-update request. The codes are in the CAN matrix (SW-14). The other
programs send 0.

**Why.**

- **Cyphal has no message that says why an update failed.** The mode of the heartbeat is "software update" as long as the bootloader
  runs, also after a failure, so a wrong CRC and a pulled cable look the same.
- **The heartbeat is sent anyway**, so the reason costs no message, no service and no code beyond one byte. It reaches each node on the
  bus, also one that joins after the failure.
- **It is the counterpart of the negative response code of UDS**, as a broadcast.

**Rejected.**

- **`uavcan.diagnostic.Record`**, a text message. It is multi-frame, needs text in the bootloader, and is lost for whoever was not
  listening.
- **A register with the last error.** It has to be asked for, and the client would have to know when.

**Consequences.**

- The flashing client ends a download as soon as it sees a failure code, with its name in the log, and does not wait for its time-out.
- The bootloader clears the code when it accepts a request, before it answers, so that the client never takes an old failure for a new one.
- The code is not kept over a reset or a power loss.

**To confirm.**

- The list of codes, when the update state machine of the bootloader is written.

---

## SW-17 · An image carries its length and its CRC-32 in its version record; the bootloader starts an image only when both match

**Decision (2026-12-24).** The version record (SW-08) gets two fields from its reserved bytes, little-endian:

| Offset | Size | Content |
|---|---|---|
| 22 | 2 | reserved, `0xFF` |
| 24 | 4 | length of the image in bytes, a multiple of 16 |
| 28 | 4 | CRC-32 of the image |
| 32 | 32 | reserved, `0xFF` |

The CRC is the CRC-32 of zlib over the whole image, with its own field and the length counted as `0xFF`. A tool of
`Nexus-STM32-FBL` pads the binary to 16 bytes and writes the two fields after the build.

**An image is valid** when its length fits the application region, its CRC matches, its initial stack pointer is in the SRAM and its
reset handler is inside the image. The bootloader applies the same rule at reset and after a download.

**Why.**

- **One rule for both moments.** A download that was cut, a flash that lost a bit and a blank region are found by the same check.
- **The record is already at a fixed offset** and its reserved bytes were kept for this. No second header, and nothing moves.
- **The length is in the image**, so the check at reset needs no information from the download.
- **CRC-32 of zlib** is in each language of the tools, and the CRC unit of the STM32 computes it.
- **The vector table is checked too**, because a correct CRC says nothing about an image linked for another address.
- **A multiple of 16 bytes** is the write unit of the flash.

**Rejected.**

- **A header in front of the image.** The vector table has to be first (SW-08).
- **The CRC at the end of the image.** The bootloader would need the length from somewhere else.
- **A "valid" flag written after the download.** It says that a download once ended well, not that the image is good now.

**Consequences.**

- An image that was not stamped is not started, also when it was flashed by the ST-LINK. The application is stamped before it is flashed.
- An image without a usable record ends a download with the code for a wrong CRC (SW-16).
- The software type in the record is not checked: the FBL-Updater is downloaded as an application.

**To confirm.**

- ~~That the Zephyr application can leave the slot free.~~ Checked on the NUCLEO-H533RE (2026-12-24): a build with the record at `0x08040400` was
  downloaded over CAN and started. The change is described in `docs/design.md` of `Nexus-STM32-App`.

---

## SW-18 · At reset the bootloader updates on a handed-over request, else starts a valid application, else stays; an update ends with a reset

**Updated by SW-24** (2026-12-25): the forced stay exists. A valid application that has failed 3 starts in a row is not started.

**Decision (2026-12-24).** The bootloader starts at each power-up and reset, and decides once, in this order:

1. **The application handed over a request** (SW-10): download the file it names.
2. **The application is valid** (SW-17): jump to it.
3. **Neither:** stay, and wait for a software-update request on the bus.

**After a good download the bootloader resets the device**, and the rule above starts the new application.

**The hand-off record**, at the start of the backup SRAM, 268 bytes, little-endian:

| Offset | Size | Content |
|---|---|---|
| 0 | 4 | magic value, `0x4F48584E` |
| 4 | 1 | node ID of the file server, the node that sent the request |
| 5 | 1 | length of the path, 1 to 255 |
| 6 | 2 | reserved, 0 |
| 8 | 256 | path of the file, without a NUL at its end |
| 264 | 4 | CRC-32 of zlib over the bytes before it |

**The time-outs of a download.** Each request to the file server has 1 s for its answer and is sent 3 times. Without an answer the
update fails with the time-out code. This includes the request for the size of the file, which comes **before the erase**.

**Why.**

- **The application runs without a delay at power-up**, and a vehicle starts without a tool on the bus.
- **The request comes before the valid application**, since the application that handed it over is itself valid.
- **A reset gives the new application the state of a power-up**: no clock, peripheral or interrupt of the bootloader is left on.
- **No answer about the size ends the update while the old application is still there.** A server that does not answer that request would
  not answer the next ones.

**Rejected.**

- **A wait at power-up** for a request on the bus. It delays each start for a rare case.
- **The user button of the Nucleo** to force the bootloader. The vehicle has no access to it.
- **A jump straight after the download.** The bootloader would have to undo each driver.
- **A download without the size** when the server does not answer. It erases the application on the word of a silent server.

**Consequences.**

- **A valid application that cannot hand over keeps the bootloader out of reach of the bus.** Until a forced stay exists, the way out is the ST-LINK.
- **A forced stay** is planned, out of scope now. It is one more condition, tested before the application is started.
- The bootloader clears the magic value once it has read the record, so a request is followed once.
- The node that sends the request has to be the file server.

**To confirm.**

- ~~That the record survives the reset.~~ Checked on the NUCLEO-H533RE (2026-12-24): a record written by the debugger and a software reset
  started the download.
- The same with the record written by the application.

---

## SW-19 · The bootloader clocks its CAN from the 24 MHz crystal, keeps the core on the internal oscillator and polls the bus

**Decision (2026-12-24).** The 24 MHz crystal of the board feeds FDCAN2 directly. The core stays on the clock it has after a reset, the
internal oscillator at 32 MHz, without a PLL. The CAN frames are **polled in the main loop**, with a hardware filter that lets
through only the services addressed to the node. No interrupt is used for the bus.

**Why.**

- **The bus needs the crystal, the core does not** (SW-14). The two clocks are independent, so nothing else changes.
- **The core is fast enough**, measured below, and without a PLL there is nothing to undo.
- **Polling keeps one flow of control.** The receive FIFO holds 3 frames, 0.7 ms on a full bus, and the longest step of the loop, a frame
  for the LED stick, takes 0.24 ms.
- **Erasing bank 2 does not stop the code**, which runs from the SRAM (SW-07).

**Rejected.**

- **The core on the PLL**, up to 250 MHz: more start-up code and flash wait states for a download that the bus limits.
- **An interrupt with a software FIFO.** It adds shared state, and is the next step if a frame is ever lost.

**Consequences.**

- A step added to the main loop has to stay well below the 0.7 ms of the FIFO.
- With a broken crystal the bootloader stays off the bus and shows the idle pattern.

**To confirm.**

- ~~The bit timing with the USB adapter.~~ Checked on the NUCLEO-H533RE (2026-12-24): no error on the adapter, a 256 KB image in 12.5 s without a
  lost frame, and the flash identical to the file. A second node on the bus is still to be tested.

---

## SW-20 · The STM32 repositories take `Nexus-Common` as a git submodule at a tag, and generate the header in their build

**Updated by SW-32** (2026-12-27): between two phases the submodule is at a commit of `main`, not at a tag.

**Updated by SW-22** (2026-12-25): the submodule also brings the Cyphal stack and the STM32 contract. The application pins the same repository in its west manifest.

**Decision (2026-12-24).** `Nexus-STM32-FBL` holds `Nexus-Common` as a git submodule at a tag. Its build runs the generator of the
submodule and fails when the version of the matrix is not the one pinned in the project settings. The generated header is not committed.

**Why.**

- **The tag is part of the commit**, like the other pinned code, and a clone gets it with one command.
- **The build needs no download step**: the generator and the matrix are in the clone, so it also works offline.

**Rejected.**

- **Downloading the header of the release** (SW-14). It adds a network access and a checksum to the build. It also needed a login while `Nexus-Common` was private.
- **A committed copy of the header.** Nothing would show that it differs from the tag.

**Consequences.**

- The build needs Python with PyYAML.
- **`Nexus-Common` is public**, since 2026-12-24, so that anyone can build the public `Nexus-STM32-FBL`.
- The application is a west workspace. It can pin the same tag in its manifest instead of a submodule.

---

## SW-21 · The logic of the bootloader is tested on the PC with doctest, against fakes of the hardware

**Decision (2026-12-24).** The host tests of `Nexus-STM32-FBL` use **doctest**, pinned as a submodule. They are a CMake project of their own, built with the
compiler of the PC and its address and undefined-behaviour sanitizers. The flash, the CRC unit and the CAN controller are replaced by fakes.

**Why.**

- **A failed erase, a lost answer and a torn write are hard to cause on a board** and easy in a fake.
- **doctest is one header**, needs no library and compiles fast.

**Rejected.**

- **GoogleTest**: a library to build, with a mocking framework that is not needed.
- **`static_assert` only**: enough for a CRC, not for a sequence of a thousand steps.

---

## SW-22 · What the programs share is in one repository, `Nexus-Common`: the CAN matrix, the Cyphal stack and the STM32 contract; the application does not use the FBL's repository

**Decision (2026-12-25).** `Nexus-CAN-Utils` is renamed **`Nexus-Common`** and holds each thing that two NEXUS programs share:

| Folder | Holds | Came from |
|---|---|---|
| `matrix/`, `generator/` | the CAN matrix and its generator (SW-14) | - |
| `cyphal/` | the in-house Cyphal stack (SW-02), header-only | `Nexus-STM32-FBL` |
| `stm32/` | the contract between the bootloader and the application: the memory map (SW-12), the version record (SW-17), the hand-off record (SW-18), the tool that stamps an image | `Nexus-STM32-FBL` |

The flashing client is written there too, as before (SW-01).

- **The application never pins the FBL's repository.** Each of the two pins `Nexus-Common` at a tag, and neither has the code of the other.
- **One version covers the whole repository.** It is the `version` of the matrix, and the build of each consumer checks it (SW-20).
- **A change that a consumer has to follow is a breaking version**: the minor number while the major one is 0, the major number after
  that. The bootloader and the application then move to the new tag together.
- **The hand-off record is tested against reference records**, two records byte by byte in `Nexus-Common`. The application checks that it
  writes them, the bootloader that it reads them.

**Why.**

- **The application needs the contract, not the bootloader.** It pinned a commit of the whole FBL for three headers, the stack and a script, so
  each change of the FBL looked like a change of the application's dependencies.
- **The second user of the stack exists.** SW-02 left the move open until the FBL works. It does (SW-19), and the application runs on the
  same stack.
- **The contract belongs to neither side.** In the FBL, the application could only follow it.

**Rejected.**

- **A repository of its own for the STM32 contract.** The scope is cleaner, but it is one more repository, tag and pin for three headers and a script.
- **The name `Nexus-CAN-Utils` kept.** A flash map is not about CAN.
- **A version for each part.** Two schemes of tags in one repository, and each consumer uses more than one part.
- **The FBL still pinned for the test of the hand-off record**, which compiled the FBL's own reader. The reference records replace it.

**Consequences.**

- **Nothing in a build shows that the FBL and the application on a board pin different contracts.** The rule of the breaking version is what
  prevents it. A change of the memory map or of the hand-off record also needs both images flashed.
- A fix of the stack raises the version of the matrix, also when no identifier changed.
- The tests of the stack run in the CI of `Nexus-Common`. The FBL has no CI yet.
- The Linux programs get the STM32 headers with the tag and do not use them. Whether they use the stack is still open (SW-01).
- **Only what two programs share goes there**, so that it does not become a place for everything.

**To confirm.**

- ~~That the move changes nothing in the programs.~~ Checked by building both before and after it (2026-12-25): the image of the FBL, in
  both variants, and the image of the application are identical byte for byte.

---

## SW-23 · The application is written in C++17, without exceptions, RTTI and heap

**Decision (2026-12-25).** The code of `Nexus-STM32-App` is **C++17**, as the bootloader (SW-03): no exceptions, no RTTI, no heap. It takes the
headers of the toolchain's C++ library (`CONFIG_REQUIRES_FULL_LIBCPP`), and of these only the ones that need no run-time support, such
as `<type_traits>` and `<cstdint>`. A Zephyr driver of our own is written in C, as Zephyr's drivers are.

**Why.**

- **The shared stack is C++17** (SW-02, SW-22), and the application is its user.
- **The logic is written the same way in both programs**: the hardware is a template parameter, checked at compile time, and tested on the PC (SW-21).
- **Zephyr supports it** as an option. Its default is C++11, which the stack does not compile with.

**Rejected.**

- **C**, the language of Zephyr. It would need a second Cyphal stack or a C layer over this one.
- **Zephyr's minimal C++ library.** It has no `<type_traits>`.
- **C++20 now.** It is the planned later step of SW-03, and the shared stack ties the two programs together.

**Consequences.**

- A later move to C++20 starts with `Nexus-Common`, which has to build in each consumer.
- Unlike the bootloader, the application links the C library and Zephyr. The rule on exceptions and RTTI is held by Zephyr's configuration, the
  one on the heap by review.

---

## SW-24 · The bootloader stays after 3 starts that the application has not confirmed; it starts the independent watchdog before the application

**Decision (2026-12-25).** The bootloader counts each start of the application, and the application confirms that it runs. After 3 starts in a row
without a confirmation, the bootloader stays and waits for an update. "Application" here means each image in the application region, the
FBL-Updater included.

**The rule at reset**, which replaces the one of SW-18:

1. **The application handed over a request:** download the file it names.
2. **The application is not valid:** stay.
3. **The start record holds 3 starts:** stay, with the status code `start_failed` (22) in the heartbeat until the next request.
4. **Otherwise:** add 1 to the start record, start the independent watchdog, jump to the application.

**The start record** is in the backup SRAM, right after the 512 bytes of the hand-off record (SW-10), at offset `0x200`. 12 bytes, little-endian:

| Offset | Size | Content |
|---|---|---|
| 0 | 4 | magic value, `0x5453584E` |
| 4 | 4 | number of starts without a confirmation |
| 8 | 4 | the same number with each bit inverted |

A record with another magic value, or whose two numbers do not match, counts as 0 starts.

**The values:**

| Value | Set to | Because |
|---|---|---|
| Starts without a confirmation | 3 | one reset by accident does not take the application away |
| Time-out of the watchdog | 2 s nominal, 1.9 s to 2.2 s | its clock is 29.76 kHz to 33.6 kHz (DS14539 Rev 3, Table 46). It is far above the 10 ms of the application's bus thread, and leaves time for the start of Zephyr |
| Confirmation | after 10 s of operation of FDCAN2 | long enough to catch a crash soon after the start |

**Who clears the record:** the application, to confirm; and the bootloader, when a downloaded image is valid, so that a new image has its own 3 starts.

**What the application has to do:**

- **Refresh the watchdog from the thread that serves the bus.** That thread is what makes the application replaceable, so it is the one to watch.
- **Confirm without needing another node.** FDCAN2 has been started and its thread has run for 10 s. An answer from the bus is not part of it, or
  an application alone on the bus would count as failed.

**Why.**

- **A valid image can still crash.** The CRC says that the image is the one that was sent, not that it works. Until now only the ST-LINK
  could replace such an application (SW-18).
- **The counter alone does not see an application that hangs**, and Zephyr halts after a fatal error. The watchdog turns both into a reset.
- **The bootloader starts the watchdog**, so that a hang before the first line of the application is covered too.
- **The independent watchdog** has its own clock, cannot be stopped by the software once it runs (RM0481 Rev 5, section 49.4.3), and gives a system
  reset (Table 545).
- **The backup SRAM is kept over a system reset** (RM0481 Rev 5, Table 43), and both programs use it already.

**Rejected.**

- **The reset cause instead of a counter.** One watchdog reset in a drive would take the application away, and a crash that ends in a software
  reset looks like a normal one.
- **The counter in the flash.** Each start would wear a sector, and the reserve has no owner.
- **A confirmation at the first heartbeat.** It would accept an application that crashes a second later, and a crash loop would never be counted.
- **A wait at power-up and the user button**, as in SW-18.

**Consequences.**

- **Breaking for each application** (SW-22): one that does not refresh the watchdog is reset after 2 s, and after 3 starts the bootloader stays. The
  application of today does not. The start record and the status code go into `Nexus-Common`, as `v0.3.0`, before the bootloader uses them.
- **The FBL-Updater refreshes the watchdog while it erases and writes the flash.**
- **Three resets within 10 s of each start count as failed starts.** On the bench, the reset button is then a way to force the stay.
- **The stay ends with an update or a power loss.** After a power loss the record is noise, unless VBAT keeps it, and the application gets 3 new starts.
- **Not covered: an application that confirms its start and then fails to hand over a request.** On the bench the resets above help, else the ST-LINK.
- A debugger that halts the application has to freeze the watchdog (`DBG_IWDG_STOP`).
- The time-outs of the drive commands and the safe stop are Phase 2, and may need a shorter time-out than this one.

**To confirm.**

- That the watchdog is off after each reset, also a software reset, so that it does not run in the bootloader. By the manual only its own reset stops it.
- The start of the application within the time-out, measured on the board.
- What the first read of the record gives after a power loss: the backup SRAM has ECC (SW-10).

---

## SW-25 · The messages that drive are Cyphal over CAN, like the flashing and the test messages

**Updated by SW-35** (2026-12-27): the messages, their types and their periods are written.

**Decision (2026-12-27).** The RT-Node and the Linux-Node exchange the messages of the vehicle (motion request, mode request, motion state, faults) as
**Cyphal** messages on the 500 kbit/s classic CAN bus. This answers the question SW-01 left open. One protocol runs on the bus, and one matrix
in `Nexus-Common` describes it (SW-14).

**Why.**

- **The stack, the matrix and its generator exist** and carry the flashing and the test messages already.
- **One protocol needs no split of the identifiers** between two kinds of traffic.

**Rejected.**

- **A matrix of plain CAN identifiers beside Cyphal.** It is the familiar way, but it brings a second description format and separate ID ranges.

**Consequences.**

- The set of messages, their types, periods and time-outs are still to be written, in Phase 2. The public UDRAL types stay a candidate (SW-15).
- The test messages of SW-15 are then removed or replaced.

**To confirm.**

- The bus load with the drive messages, once their periods are known.

---

## SW-26 · Six applications on the Linux-Node; the vehicle gateway, the motion manager and the recorder come first

**Updated by SW-37** (2026-12-29): a seventh application, `gamepad-gateway`, optional and after the others.

**Decision (2026-12-27).** The Linux-Node's share of the vehicle's functions ([SYS-05](SYS-System-Decisions.md)) is split into six applications:

| Application | Does | Order |
|---|---|---|
| `vehicle-gateway` | Carries the vehicle messages between CAN and the applications. The only application that speaks Cyphal for the Linux-Node (node 20) | first |
| `motion-manager` | Arbitrates the motion requests (manual, teleop, later autonomous), times out each source, sends one request | first |
| `recorder` | Writes each message with its time to a file: to explain a stop or a fault, to tune the control, to replay a drive | first |
| `odometry` | Integrates the reported speed and steering angle into a pose | later |
| `supervisor` | Watches the health of the applications, shuts Linux down on a low pack | later |
| `remote-gateway` | Carries the chosen messages between the vehicle and the laptop (SW-28) | later, before the remote driving |

**Why.**

- **Only one application knows the bus.** The others do not change when the matrix does, and can be tested on a PC without CAN.
- **Each has one reason to change**, its own repository and its own releases, as the phase plan has it.
- **"Motion", not "movement"**: it is the word of the logical view (`Nexus-Logical-203`, motion request).

**Rejected.**

- **One program for everything.** Fewer parts, but a crash of the recorder would stop the drive commands.
- **All six at once.** Three are enough to carry a request to the RT-Node and to see what happened.

**Consequences.**

- `vehicle-gateway` grows out of the heartbeat program of Phase 1 (`Nexus-Physical-02-04`), whose requirements do not change.
- The flashing client (`Nexus-Physical-02-05`) stays a program and a node of its own (SW-15).
- The applications are the elements 02-04 and 02-07 to 02-11 of `Nexus-Physical-02`. The first three have requirements of their own.
- They are Phase 2 work. None of them gates Phase 1.

**To confirm.**

- ~~The language of each application.~~ Decided in SW-34.

---

## SW-27 · The applications of the Linux-Node talk over MQTT, with a local Mosquitto broker

**Updated by SW-36** (2026-12-28): the topics are written, and what is sent on each.

**Decision (2026-12-27).** The applications exchange messages over **MQTT**. The broker is **Mosquitto**, on the Linux-Node, and it accepts local
connections only.

- **A command is never kept.** Motion and mode requests go out with QoS 0, not retained, and with a sequence number, so that a receiver drops an old one.
- **The emergency stop is the exception**: QoS 1, never discarded for its age, and repeated on the bus until the vehicle has left the manual mode. A late or a double stop does no harm, a lost one does.
- **A state is retained**, such as the current mode, a low pack, the reason of the last stop or the present fault codes, so that an application that starts late has it at once. The broker keeps nothing over a restart.
- **A state does not outlive its source**: the mode becomes unknown when the RT-Node or the vehicle gateway is lost. Unknown does not count as
  standby: another source of motion waits until the RT-Node reports standby or fault.

**Why.**

- **Mature and widely used**, with a public standard (MQTT 5.0, OASIS).
- **Available for our image**: the Yocto layers in use have recipes for Mosquitto and for the Paho C++ client. Zenoh has none.
- **Memory.** The node has 512 MB. In the one comparison read, Zenoh took 374 MB more than FastDDS (arXiv 2505.02734v2, on a PC and with messages
  up to 4 MB, so not a figure for this board).
- **Speed does not decide it.** A 64-byte message took 27 us through Mosquitto on a PC, against 10 us with Zenoh (arXiv 2303.09419), and the requests are
  tens of milliseconds apart.

**Rejected.**

- **Zenoh between the applications too.** It needs no broker and would be the same technology as SW-28. It is younger, and some functions we would use are
  marked unstable, such as the cache for a late subscriber.
- **ROS 2 on this node.** Heavy for the board, and it hides the Linux side that the project wants to teach. It stays planned for the Pi 5.
- **SOME/IP (vsomeip).** Close to the AUTOSAR ground already known, and the slowest in discovery in the comparison.
- **iceoryx2.** Shared memory pays off for large data. It is the candidate for camera frames, decided in Phase 4.
- **D-Bus for the vehicle data.** Made for system services (SW-30).

**Consequences.**

- **The broker is in the path of the drive commands.** If it stops, the requests stop, and the RT-Node stops the vehicle by its own time-out (SYS-05).
  systemd restarts it (SW-30).
- **A queued command is as dangerous as a retained one.** A receiver of commands uses no persistent session.
- The topics are part of the interface between the applications and need one definition, as the matrix is for the bus.

**To confirm.**

- That the Paho client of the image connects over a Unix socket. Otherwise the broker listens on the loopback interface only.
- Latency and memory on the board, with the first three applications.

---

## SW-28 · Zenoh over TLS carries the link to the laptop, through our own remote gateway

**Decision (2026-12-27).** The vehicle and the laptop talk over **Zenoh**, with TLS, on Wi-Fi. On the vehicle one application of our own,
`remote-gateway`, stands between Zenoh and MQTT, and passes only the messages it has been told to pass.

**Why.**

- **One place decides what crosses.** The laptop never reaches the broker, the bus or another application.
- **The gateway knows the link**, so it can tell a lost operator from a quiet one.
- **Zenoh is made for this side**: publish/subscribe and queries over a network, with TLS and access rules. It is also the technology the project wants to
  learn, and ROS 2 has a middleware on it (`rmw_zenoh`) for the later phases.

**Rejected.**

- **`zenoh-bridge-mqtt`**, the ready-made bridge. It is an MQTT broker itself, so it would replace Mosquitto or run beside it, and its README does not mention
  retained messages, which SW-27 uses.
- **MQTT over TLS to the laptop.** The simplest, with one technology in all. It teaches nothing new, and opens the broker to the network.

**Consequences.**

- **An unprotected link is not an option, not even for a first test on Wi-Fi.** The laptop can move the vehicle. PX4 gives the same warning for its own Zenoh link.
- **The age of a request counts on the clock of the vehicle.** The gateway sends a time stamp each 50 ms, and the laptop returns the last one with each request. So the
  clocks need no synchronisation, and requests that the Wi-Fi held back are seen as old.
- **The lost link is detected by our own time-outs**, in the gateway and the motion manager. The default lease of a Zenoh link is 10 s, too long
  for a moving vehicle.
- Zenoh has no recipe in the layers in use: one has to be written, with its Rust build.
- ROS 2 programs will not see our messages by themselves: `rmw_zenoh` uses its own keys and the CDR format. The gateway to ROS 2 in the phase plan stays.

**To confirm.**

- The memory of the gateway on the board.
- That the laptop connects straight to the gateway, without a Zenoh router.
- The version: 1.10.2 is the latest one found, and a 2.0 has been announced.

---

## SW-29 · The messages between the applications, and to the laptop, are Protobuf

**Updated by SW-36** (2026-12-28): the messages are written.

**Decision (2026-12-27).** The payload of each MQTT and Zenoh message is a **Protocol Buffers** (proto3) message. The definitions are written once and
shared by the applications and the laptop.

**Why.**

- **Neither MQTT nor Zenoh defines the content of a message.**
- **It can change without breaking**: a field can be added, and an old program ignores it.
- **C++ and Rust from one definition**, and the recipe is in the Yocto layers.

**Rejected.**

- **JSON.** Readable, but with no generated types.
- **The Cyphal types (DSDL) up to the applications.** It would tie each application to the bus, which SW-26 avoids.

**Consequences.**

- **The definitions are in `Nexus-Common`** (SW-22), beside the CAN matrix, and with them the names of the MQTT topics (SW-27). They are few and small, and
  tags are rare (SW-32), so a change of an application message does not make the STM32 programs move.
- **The generated code is not committed.** Each application generates it in its build, as the header of the matrix (SW-20).
- `protoc` and the library have to be of one version. Both come from the SDK (SW-31).
- A field number is never reused.
- The bus keeps its Cyphal types (SW-25). `vehicle-gateway` converts between the two.

**Rejected as well: a repository of its own for the messages.** One more repository and pin, for a few small files.

---

## SW-30 · systemd starts, watches and restarts the applications; D-Bus is used only to power off

**Decision (2026-12-27).** Each application, and the broker, is a **systemd** service. systemd owns the start order, the restart after a crash and the software
watchdog, which each application refreshes. **D-Bus** is used only for the `supervisor` to ask systemd-logind for the power-off.

**Why.**

- **It does this job already**, and it is what Linux products use.
- **An application that hangs** is seen by the watchdog, one that crashes by the restart.

**Rejected.**

- **A process manager of our own.**
- **Vehicle data over D-Bus**, see SW-27.

**Consequences.**

- The image uses systemd as its init system.
- **An application restarts without a state that moves the vehicle**: after a restart the motion manager sends nothing until it has a fresh request.

**To confirm.**

- The watchdog time of each application, when it is written.
- How containers change this, in Phase 3.

---

## SW-31 · The Linux applications are built with the standard Yocto SDK, released with the image under the same tag

**Decision (2026-12-27).** `Nexus-IMX91S-Yocto` produces the image and, from the same layers, the **standard SDK**: the cross-toolchain, the build
tools that run on the PC, and the headers and libraries of the image. **Both are released under one tag, the SDK as a container image** with the SDK
installed in it. The applications are built with the SDK, by hand and
in their CI, at a version that each repository pins.

| What | Built with |
|---|---|
| An application, daily and in its CI | the SDK |
| The applications in the image | Yocto, from source, each at its release tag (Nexus-Enabling-R009) |
| The unit tests of an application | the compiler of the PC, as in SW-21 |
| Work on a recipe | `devtool`, in the Yocto build |

**Why.**

- **The application links against the libraries that the image has**, not against those of the PC.
- **`protoc` and `libprotobuf` match**, since one recipe gives both (SW-29).
- **An application needs no Yocto build**, neither on a PC nor in its CI.

**Rejected.**

- **The extensible SDK.** It adds `devtool` for those who have no Yocto build. We have one.
- **The cross-compiler and libraries of Ubuntu.** Their versions are not those of the image.
- **The message definitions inside the SDK.** Each new field would need a new SDK.
- **The installer as the release.** Each CI run would install it again, and the host tools beside it, such as CMake extras, would differ from PC to PC.

**Consequences.**

- **A library has to be in the SDK to compile and in the image to run.** One list in the Yocto repository gives both.
- First contents: C++, Paho MQTT and Protobuf. Rust joins with the `recorder` (SW-34), Zenoh with `remote-gateway` (SW-28).
- A release is public, so what the SDK contains has to be free to redistribute: no proprietary NXP package, and the source of the GPL parts available.

- **An application pins a version of the container**, never `latest`, or a new SDK would change its build without a commit.
- The installer that Yocto writes is a step on the way to the container and is not released.
- This container builds on a PC or in the CI. The containers of Phase 3 isolate services on the board, and are another thing.

**To confirm.**

- The registry. The proposal is the one of GitHub, beside the repositories.

---

## SW-32 · `Nexus-Common` is tagged at the end of a phase; between two tags its users pin a commit

**Decision (2026-12-27).** A commit or a merge in `Nexus-Common` gets no tag of its own. **A tag is made between phases**, on Hedi's word. During a phase,
each program pins a **commit of `main`**.

**Why.**

- **A tag then means something**: the interfaces with which a phase was finished.
- **A pinned commit is as exact as a tag.** A submodule and a west manifest hold a commit anyway.

**Consequences.**

- **The version in `matrix/nexus.yaml` still rises with each change that a user has to follow** (SW-22), without a tag. The check in the builds compares this
  number (SW-20), so it works as before.
- The bootloader and the application still move together to a commit that changes their contract.
- **At the end of a phase each program moves to the tag**, before the phase is closed. The requirements that ask for a pinned tag (Nexus-Enabling-R010 and
  R011, Nexus-Physical-02-03-R006, Nexus-Physical-04-R006) are checked then.
- The other repositories keep their own release tags. This rule is for `Nexus-Common` only.

---

## SW-33 · The recorder writes MCAP files

**Decision (2026-12-27).** The `recorder` (SW-26) stores the messages of the applications in **MCAP** files: each message as it arrived, with its time, its
topic and, once per file, its Protobuf definition.

**Why.**

- **The definitions are in the file.** A recording can still be read after the messages have changed, with no other file, unlike a CAN trace that needs its DBC.
- **The recorder does not decode.** It writes the bytes that it receives.
- **It only appends**, and a file that was cut off can be recovered.
- **The tools exist**: Foxglove and PlotJuggler show the files, and there are libraries for C++, Rust and Python. ROS 2 records in it too, for Phase 4.

**Rejected.**

- **CSV or a text log.** Large, without types, and one table for each kind of message.
- **SQLite.** The tables and the viewer would be ours to write.
- **MDF4**, the automotive measurement format. Made for signals more than for messages, and less supported by the open robotics tools.
- **A format of our own.** Each tool would be ours to write.

**Consequences.**

- **The last seconds before a power cut matter most.** MCAP collects messages in chunks before it writes them, so the chunks are kept small and the recorder writes
  to the card about once a second.
- **The recordings get a size limit**, and the oldest files are deleted first. A rough estimate is 150 MB per hour, for 500 small messages per second.
- No recipe for MCAP was found in the Yocto layers in use, so one has to be written. *Updated by SW-34:* the recorder is in Rust,
  so MCAP comes as a Rust package that its recipe lists, and not as a library of the SDK.
- `candump` stays the tool for the raw traffic of the bus.
- A replay into MQTT needs a small tool of our own.

**To confirm.**

- The loss at a power cut, tested on the board, and the load of writing once a second on the SD card.
- The size limit, once the real data rate is known.

---

## SW-34 · C++ for the vehicle gateway and the motion manager, Rust for the recorder and the remote gateway

**Updated by SW-37** (2026-12-29): `gamepad-gateway` is in C++.

**Decision (2026-12-27).** The Linux applications (SW-26) are written in two languages:

| Application | Language | What decides it |
|---|---|---|
| `vehicle-gateway` | C++ | The library: the in-house Cyphal stack is C++17 (SW-02) |
| `motion-manager` | C++ | It is in the path of the drive commands, which is no place for a first program in a new language |
| `recorder` | Rust | If it fails, a recording is lost and the vehicle still drives |
| `remote-gateway` | Rust | The library: Zenoh is written in Rust (SW-28). It is also the one that faces the network |
| `odometry`, `supervisor` | open | Decided when they start, with the experience of the recorder |

**How a language is chosen**, for the next application too. The first question with a clear answer decides:

1. Which library can it not do without, and in which language is that library?
2. What happens when it fails while the language is still being learned?
3. What does it mostly do? Rust pays off for data from the network, for concurrent work and for programs that run for long.
4. What does the project want to learn?

**Why.**

- **The applications share messages, not code** (SW-27, SW-29), so none of them can tell the language of another.
- **The recorder prepares the remote gateway**: Rust and its Yocto build are learned on a simple program, before Zenoh and TLS are added.

**Rejected.**

- **C++ for all of them.** One toolchain, but the remote gateway would use Zenoh through a binding.
- **Rust for all of them.** The Cyphal stack would need a wrapper or a second implementation.

**Consequences.**

- **`vehicle-gateway` is written first**, so that MQTT and Protobuf are known when Rust begins.
- The SDK needs the Rust toolchain from the recorder on, earlier than SW-31 had it.
- The Yocto recipe of a Rust application lists each Rust package that it uses.

**To confirm.**

- That the Yocto release in use gives a Rust toolchain in the SDK. To test before much of the recorder is written.
- The Rust libraries for MQTT, Protobuf and MCAP.

---

## SW-35 · Three messages of our own and three commands drive the vehicle; integers with a factor and an offset on the bus, the layout in the CAN matrix

**Decision (2026-12-27).** The set that SW-25 left open is three messages and three commands, in the CAN matrix of `Nexus-Common` from version 0.4.0 on.

| Message | From, to | Sent | Bytes | Content |
|---|---|---|---|---|
| `motion_request` | Linux-Node, RT-Node | each 50 ms | 4 | speed, curvature |
| `motion_state` | RT-Node, Linux-Node | each 50 ms | 7 | measured speed, commanded steering angle, pack voltage, mode, low and empty pack, reason of the last safe stop, stop counter |
| `fault_state` | RT-Node, Linux-Node | each 1000 ms and on a change | 6 | the present faults and the stored faults, one bit each |

| Command | Accepted from | Refused |
|---|---|---|
| `enter_standby` | Linux-Node | while a fault is present in the fault mode |
| `enter_manual` | Linux-Node | unless the conditions of `Nexus-Physical-01-R034` hold |
| `emergency_stop` | each node | never |

- **The commands use the standard service `uavcan.node.ExecuteCommand`**, with numbers of our own. An answer of success means accepted: the mode is the one in `motion_state`.
- **The emergency stop has a higher priority** (1, immediate) than the rest of the bus (4, nominal).
- **The bus carries integers.** The matrix gives each signal a factor and an offset: physical value = raw value * factor + offset. The steering angle is in degrees.
- **The faults have a message of their own.** It carries faults, which stop the vehicle, and minor faults, which are only reported. A request for the standby mode clears the stored ones that are gone.
- **The code that packs the messages is shared**, in `drive/` of `Nexus-Common`, for the application and the vehicle gateway.

**Why.**

- **No public Cyphal type fits.** None has a curvature. Its types for a motion along or around an axis take 12 bytes each, two frames. A single speed or angle has a type, but then each value needs a message. Checked at commit `86e2f332`.
- **Speed and curvature belong together.** In two messages, the RT-Node could apply a new speed with an old curvature.
- **One frame for each message.** A classic CAN frame has 7 bytes for the content, and a second frame costs as much bus time as the first.
- **A command is an event, not a state.** A mode that is repeated in each motion request would take the vehicle back to manual after a safe stop, against `Nexus-Vehicle-R044`. An emergency stop must also work when no motion request is sent.
- **The service answers**, so a refusal is seen, and the stack has it already for the software update.
- **One bit for each fault** shows each fault in one frame, however many there are.
- **The stop counter** tells two safe stops with the same reason apart, in a recording.

**Rejected.**

- **The standard emergency stop command, 65531.** It means a safe state until a restart. Our vehicle returns to the standby mode without one.
- **The setpoint types of UDRAL**, such as `Vector2`. They are the right size, but the meaning of their fields is written nowhere in the type.
- **Floats on the bus**, which Cyphal prefers, with SI units. A 16-bit integer has a fixed resolution and is readable in a `candump`.
- **The fault codes in `motion_state`.** It has 4 bits left, room for the three faults of today and one more, and it would tie each fault to the motion.
- **One wider meaning of "fault".** The vehicle enters the manual mode only without a fault, so a harmless one would keep it from driving. The minor fault is a term of its own.

**Consequences.**

- `Nexus-Physical-01-R050` and `R065` name the fault state instead of the fault mode and the motion state, `R067` clears the stored faults, and `R069` sets the period. The glossary defines the terms.
- **A generic Cyphal tool such as `yakut` cannot decode our messages**, since they have no DSDL file. The generator can write one if it is missed.
- **The types have version 0.1**, which Cyphal lets change. They become 1.0 when the vehicle has driven with them.
- **The test messages of SW-15 stay until T2.3 has passed**, then they go.
- `Nexus-Physical-01-R068` lets the Linux-Node only request a mode, as `R032` does for the motion requests.

**To confirm.**

- The bus load. The estimate, with each frame at its longest, is 1.3 % for the driving messages and both heartbeats, and 2.2 % while an emergency stop is repeated.
- The period of `motion_state`: 50 ms is chosen for the odometry and the recordings, not measured.

---

## SW-36 · Ten MQTT topics carry the driving messages; the mode is sent all the time, says why it is unknown, and a refused mode request is answered, not a fault

**Decision (2026-12-28).** The topics and the messages that SW-27 and SW-29 left open are in `proto/` of `Nexus-Common`. The table of the topics is
generated there, in `docs/mqtt-topics.md`, and is not repeated here. The choices behind them:

- **The mode has a topic of its own and is sent with each motion state**, each 50 ms, not only on a change. It is retained.
- **One message tells each loss.** The mode is then unknown, with the reason: the RT-Node is lost, or the vehicle gateway is lost.
- **A refused mode request is no fault.** The vehicle gateway publishes an answer to each mode request that it has sent: accepted, refused, or no answer. The mode stays as it is.
- **The pack, the last safe stop and the faults are sent on a change** and retained. While the mode is unknown, they are the last known ones.
- **The values are physical, as floats.** The factor and the offset stay on the bus.
- **The number of a mode, a stop reason or a fault is the one of the CAN matrix plus one.** Zero means that nothing was sent. A check in `Nexus-Common` compares the two.

**Why.**

- **The motion manager waits for a later report** of standby or fault before it lets another source move the vehicle (`Nexus-Physical-02-07-R008`). If the vehicle is in standby already, a message on a change would never come.
- **MQTT has one last will for each connection.** With a second topic for the RT-Node, a gateway that crashes would leave "RT-Node present" on the broker.
- **A refusal means that the RT-Node has protected the vehicle.** It is an event, so it is never "gone", as a fault has to be before the vehicle leaves the fault mode.
- **Protobuf does not send a zero.** An empty message then reads as an unknown mode and a request that is too old.

**Rejected.**

- **A refused mode request as a fault.** A request for the manual mode with the throttle held would need a fault to be cleared, and a request from the Tester, which is refused (`Nexus-Physical-01-R068`), would stop a moving vehicle.
- **The mode only on a change**, and **a topic for the loss of the RT-Node**, for the reasons above.
- **The numbers of the faults without names.** A recording would show a number where a viewer can show the name.

**Consequences.**

- `Nexus-Physical-01-R070` has the RT-Node answer each mode request, and `R071` refuse the manual mode during a safe stop instead of ignoring the request.
- `Nexus-Physical-02-04-R026` and `R027` publish the answer to a mode request, and the missing one after 0.2 s.
- A new mode, stop reason or fault goes into the matrix and into the Protobuf definition in one change.
- **The software requirements of the vehicle gateway that read the faults from the motion state** (`VGW-SWR-018` and `VGW-SWR-019`) need new wording: the faults are in the fault state (SW-35).

**To confirm.**

- **The clean stop of the vehicle gateway.** The broker sends the last will only when the connection breaks, so a gateway that is stopped normally leaves its last mode on the broker. Open, part of the design of the startup and the shutdown.
- The 0.2 s without an answer, on the bus.

---

## SW-37 · A Bluetooth gamepad is an optional second way to drive, through a gateway of its own

**Decision (2026-12-29).** The operator can also drive with a **Bluetooth Low Energy gamepad**, paired with the vehicle. The radio is the IW610 on the
FRDM board. A seventh application, `gamepad-gateway`, reads the gamepad and publishes the requests of the operator on the broker.

- **Optional, and after the laptop.** SW-28 stands: the laptop drives over Zenoh and Wi-Fi, and Phase 2 is done without the gamepad.
- **Wi-Fi keeps the rest**: telemetry, diagnostics and driving from the laptop.
- **One operator source drives at a time**: the one whose request for the manual mode the RT-Node accepted. The other one takes over only through the
  standby mode. The motion manager decides this, not the gateways. An emergency stop is taken from each of them at each time.
- **A lost Bluetooth link is an emergency stop**, sent by the gateway. It does not just fall silent.
- **Language: C++**, by the second question of SW-34: it is in the path of the drive commands, and no library asks for another language.

**Why.**

- **Driving without a laptop or a network**: switch on, take the gamepad, drive.
- **A second path to learn**: BlueZ, HID over GATT and the Linux input system.
- **A silent stick is not a lost link.** A gamepad may send nothing while the stick is held still, so the gateway repeats the last position each 50 ms, and
  the age of a request says nothing about the link. Bluetooth itself has to report the loss: its supervision time-out is set to 0.2 s at most.
- **Falling silent would be too slow.** 0.2 s to see the loss, 0.2 s in the motion manager and 0.2 s in the RT-Node are 0.6 s, above the 0.5 s of
  `Nexus-Vehicle-R040`. With the emergency stop it is 0.2 s, 0.05 s in the gateway, 0.01 s in the vehicle gateway and 0.1 s in the RT-Node: 0.36 s.
- **A change of the source must not make the vehicle jump.** The RT-Node checks the speed of zero on the requests of the source before. So the motion manager
  passes on a new source only once that source has asked for a speed of zero. With a stick held from the start, no request reaches the RT-Node, and its
  time-out brings the vehicle back to the standby mode. In the manual mode the RT-Node refuses each further request for the manual mode, so nobody takes over a moving vehicle.
- **The run identifier already tells who asked.** A program puts the same one into its motion requests and its mode requests, and the answer to a mode
  request returns it (SW-36). So no message changes.

**Rejected.**

- **Bluetooth instead of Wi-Fi for the commands.** Both radios are in one module, so a failure of the module takes both. It would also undo SW-28.
- **One gateway for both links.** They share only the message they publish. A fault in Zenoh or TLS would take the gamepad with it, and the program that
  faces the network would need access to the input devices.
- **Bluetooth Classic.** The board has Low Energy only.
- **The operator with the newest request wins.** Two operators who both hold a stick would move the vehicle in turns.

**Consequences.**

- A new element, `Nexus-Physical-02-12`, in the repository `Nexus-Gamepad-Gateway`.
- `Nexus-Common` needs a topic for the motion requests of the gamepad, and `gamepad-gateway` as a second sender of the mode requests. That is work for a session there.
- The Linux image needs the firmware of the IW610, its Bluetooth driver, BlueZ and the input devices.
- A stop after a lost link is recorded with the reason "emergency stop". The log of the gateway tells the two apart.
- With both sources connected, the first request for the manual mode can be refused, if the other source holds its stick. The motion manager then follows
  the source that asked, and a second press works.
- The operator with a gamepad alone gets no warning of a low pack, other than what the vehicle itself shows.

**To confirm.**

- **The gamepad.** None is chosen. It has to be a Low Energy one that Linux knows, and it has to accept a supervision time-out of 0.2 s. Test this before the code.
- That a time-out of 0.2 s does not stop the vehicle for nothing, with the Wi-Fi in use beside it. Wi-Fi on 5 GHz should disturb it less.
- How strong the pairing is. Many gamepads pair without a code, which encrypts the link but does not prove who is there. This is why pairing is started at the console only.
