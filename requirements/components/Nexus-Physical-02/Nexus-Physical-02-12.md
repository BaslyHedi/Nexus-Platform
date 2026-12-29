# Nexus-Physical-02-12 - Gamepad gateway

Software element, level 2, handed over: the repository in the [configuration table](../../system/Nexus-Enabling.md) derives its own software requirements from these and cites their IDs. Written to [../system/method.md](../../../system/method.md) and [rules.md](../../rules.md).

- **Purpose and boundary.** The Linux program that reads the gamepad and publishes the requests of the operator (SW-37). It is optional. It knows neither the bus nor the pairing, and it leaves the choice of the source to the motion manager.
- **Interfaces.** The input device of the gamepad, from the Linux image [02-03](Nexus-Physical-02-03.md); the broker, over MQTT with Protobuf messages (SW-27, SW-29); the motion manager [02-07](Nexus-Physical-02-07.md) takes the motion requests, the vehicle gateway [02-04](Nexus-Physical-02-04.md) the mode requests and the emergency stop.
- **Allocated functions.** 203 F1, 402 F3 and F4, 501 F1 to F3.
- **Modes.** Waiting for the gamepad; publishing.

## Requirements

### Nexus-Physical-02-12-R001

**Statement.** While the gamepad is connected, the gamepad gateway shall publish one motion request on the broker each 50 ms, with the speed and the curvature of the last reported stick positions.

- Function: Nexus-Logical-402-F03
- Derived-from: Nexus-Physical-02-R044
- Allocated-to: -
- Phase: 2
- Verification: Test The interval of the messages over 10 minutes, with the sticks held still
- Realised-by: SW
- Decisions: SW-27, SW-37

### Nexus-Physical-02-12-R002

**Statement.** While a stick is inside the dead zone of the configuration, the gamepad gateway shall request zero for the value of the stick.

- Function: Nexus-Logical-402-F03
- Derived-from: Nexus-Physical-02-R044
- Allocated-to: -
- Phase: 2
- Verification: Test The requests with the sticks released, after each stick was moved to each end
- Realised-by: SW
- Decisions: SW-37

### Nexus-Physical-02-12-R003

**Statement.** The gamepad gateway shall give each motion request the time of the publication as the time of origin.

- Function: Nexus-Logical-402-F03
- Derived-from: Nexus-Physical-02-R044
- Allocated-to: -
- Phase: 2
- Verification: Test The times in a recording
- Realised-by: SW
- Decisions: SW-27, SW-37

### Nexus-Physical-02-12-R004

**Statement.** When the operator presses the button of a mode, the gamepad gateway shall publish one request for the mode on the broker within 50 ms.

- Function: Nexus-Logical-402-F04, Nexus-Logical-501-F01
- Derived-from: Nexus-Physical-02-R022
- Allocated-to: -
- Phase: 2
- Verification: Test The button of the standby mode and the button of the manual mode
- Realised-by: SW
- Decisions: SW-27, SW-37

### Nexus-Physical-02-12-R005

**Statement.** When the operator presses the emergency stop button, the gamepad gateway shall publish an emergency stop on the broker within 50 ms.

- Function: Nexus-Logical-402-F04, Nexus-Logical-501-F02
- Derived-from: Nexus-Physical-02-R023
- Allocated-to: -
- Phase: 2
- Verification: Test The time from the input event to the message, also while the remote station drives
- Realised-by: SW
- Decisions: SW-27, SW-37

### Nexus-Physical-02-12-R006

**Statement.** If the input device of the gamepad disappears while the vehicle is in the manual mode on the request of the gamepad gateway, then the gamepad gateway shall publish an emergency stop on the broker within 50 ms.

- Function: Nexus-Logical-501-F02, Nexus-Logical-501-F03
- Derived-from: Nexus-Physical-02-R048
- Allocated-to: -
- Phase: 2
- Verification: Test The gamepad is switched off while the gamepad drives, and while the remote station drives
- Realised-by: SW
- Decisions: SW-37

### Nexus-Physical-02-12-R007

**Statement.** The gamepad gateway shall put the same run identifier into each motion request and each mode request of a run.

- Function: Nexus-Logical-203-F01
- Derived-from: Nexus-Physical-02-R049
- Allocated-to: -
- Phase: 2
- Verification: Test The identifiers in a recording with a restart of the gamepad gateway
- Realised-by: SW
- Decisions: SW-36, SW-37
