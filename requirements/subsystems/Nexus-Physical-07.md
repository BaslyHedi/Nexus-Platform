# Nexus-Physical-07 - Rear drive

System element, level 1. Realised in hardware; the recursion stops here. Written to [../system/method.md](../../system/method.md) and [rules.md](../rules.md).

- **Purpose and boundary.** Two encoder gear motors and the Encoder Motor Module.
- **Interfaces.** Supplied by [Nexus-Physical-05](Nexus-Physical-05.md); commanded by [Nexus-Physical-01](Nexus-Physical-01.md) over I2C from Phase 2; the environment through the wheels.
- **Allocated functions.** See the [allocation](../../system/physical-architecture.md): 201 F1; from Phase 2 also 201 F3 and 501 F3.
- **Modes.** Unpowered; powered and idle (Phase 1); driven.

## Requirements

### Nexus-Physical-07-R001

**Statement.** The element shall drive the rear wheels with two 12 V encoder gear motors through the Encoder Motor Module.

- Function: Nexus-Logical-201-F01
- Derived-from: Nexus-Vehicle-R008
- Allocated-to: -
- Phase: 1
- Verification: Inspection The motors and the module are fitted and wired
- Realised-by: HW

### Nexus-Physical-07-R002

**Statement.** The element shall turn the rear wheels forward and backward at the speed that the RT-Node commands over I2C.

- Function: Nexus-Logical-201-F01
- Derived-from: Nexus-Vehicle-R029, Nexus-Vehicle-R030
- Allocated-to: -
- Phase: 2
- Verification: Test Commands in both directions on the stand
- Realised-by: HW

### Nexus-Physical-07-R003

**Statement.** The element shall give the encoder count of each rear wheel to the RT-Node over I2C.

- Function: Nexus-Logical-201-F03
- Derived-from: Nexus-Vehicle-R030
- Allocated-to: -
- Phase: 2
- Verification: Test The count for 10 turns of a wheel by hand
- Realised-by: HW

### Nexus-Physical-07-R004

**Statement.** If the commands of the RT-Node end, then the element shall stop the rear wheels within 0.5 s.

- Function: Nexus-Logical-201-F01, Nexus-Logical-501-F03
- Derived-from: Nexus-Vehicle-R041
- Allocated-to: -
- Phase: 2
- Verification: Test With the wheels turning on the stand, the 5 V of the RT-Node is cut, and then the I2C lead is unplugged
- Realised-by: HW
- Decisions: HW-17
