# Nexus-Physical-08 - Steering actuator

System element, level 1. Realised in hardware; the recursion stops here. Written to [../system/method.md](../../system/method.md) and [rules.md](../rules.md).

- **Purpose and boundary.** The LD-1501MG servo and the Ackermann linkage.
- **Interfaces.** Supplied and commanded through the servo lead from [Nexus-Physical-01](Nexus-Physical-01.md) (6 V from [Nexus-Physical-05](Nexus-Physical-05.md), PWM from Phase 2); the environment through the front wheels.
- **Allocated functions.** See the [allocation](../../system/physical-architecture.md): 202 F1.
- **Modes.** Unpowered; powered and idle (Phase 1); driven.

## Requirements

### Nexus-Physical-08-R001

**Statement.** The element shall steer the front wheels with the LD-1501MG servo through the Ackermann linkage.

- Function: Nexus-Logical-202-F01
- Derived-from: Nexus-Vehicle-R009
- Allocated-to: -
- Phase: 1
- Verification: Inspection The servo is fitted and the linkage moves freely by hand
- Realised-by: HW

### Nexus-Physical-08-R002

**Statement.** The element shall turn the front wheels in response to the servo PWM by the angles that correspond to 36 degrees to each side of a single wheel in the middle of the front axle.

- Function: Nexus-Logical-202-F01
- Derived-from: Nexus-Vehicle-R031, Nexus-Vehicle-R057
- Allocated-to: -
- Phase: 2
- Verification: Test The wheel angle over the pulse width
- Realised-by: HW
