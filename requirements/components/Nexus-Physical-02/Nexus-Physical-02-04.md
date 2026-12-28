# Nexus-Physical-02-04 - Vehicle gateway

Software element, level 2, handed over: the repository in the [configuration table](../../system/Nexus-Enabling.md) derives its own software requirements from these and cites their IDs. Written to [../system/method.md](../../../system/method.md) and [rules.md](../../rules.md).

- **Purpose and boundary.** The Linux program that speaks Cyphal for the Linux-Node. In Phase 1 it publishes the node's heartbeat, logs the RT-Node's, and sends the test messages and checks the echoes (SW-15): the *heartbeat program* of the phase plan. From Phase 2 it carries the vehicle messages between the bus and the applications (SW-26).
- **Interfaces.** The bus through SocketCAN; the CAN matrix, pinned (SW-32); from Phase 2 the broker, over MQTT with Protobuf messages (SW-27, SW-29).
- **Allocated functions.** 203 F1 and F7, 401 F1, 402 F2, 501 F1 to F3 and F5, 503 F2 and F4.
- **Modes.** Running.

## Requirements

### Nexus-Physical-02-04-R001

**Statement.** The vehicle gateway shall publish a Cyphal heartbeat at the rate set in the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R004
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-01

### Nexus-Physical-02-04-R002

**Statement.** When the vehicle gateway receives a heartbeat from the RT-Node, the vehicle gateway shall log the heartbeat.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R005
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW

### Nexus-Physical-02-04-R003

**Statement.** When asked on the console, the vehicle gateway shall print the name and the version of the vehicle gateway.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-02-R009
- Allocated-to: -
- Phase: 1
- Verification: Test T2.1
- Realised-by: SW

### Nexus-Physical-02-04-R004

**Statement.** The vehicle gateway shall publish the test_readiness_command, test_speed_request and test_steering_request messages at the periods set in the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R014
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-02-04-R005

**Statement.** The vehicle gateway shall give each test_speed_request and test_steering_request message a value different from the value of the previous message.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R014
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-02-04-R006

**Statement.** When the operator gives a readiness on the console, the vehicle gateway shall send the readiness in the test_readiness_command message.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R014
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-02-04-R007

**Statement.** When the echo of a test request arrives with the value sent, the vehicle gateway shall log the time between the request and the echo.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R015
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-02-04-R008

**Statement.** If a speed or steering test request passes the period set in the CAN matrix without an echo of the value sent, then the vehicle gateway shall log an echo error.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R015
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-02-04-R009

**Statement.** When a test_state message arrives, the vehicle gateway shall log the readiness and the health of the message.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R016
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-02-04-R010

**Statement.** When asked for the node info, the vehicle gateway shall report the node name of the CAN matrix.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-02-R017
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-14

### Nexus-Physical-02-04-R011

**Statement.** When a motion request message arrives on the broker, the vehicle gateway shall send the motion request of the CAN matrix within 10 ms.

- Function: Nexus-Logical-401-F01, Nexus-Logical-203-F01
- Derived-from: Nexus-Physical-02-R018
- Allocated-to: -
- Phase: 2
- Verification: Test The time from the broker message to the frame on the bus
- Realised-by: SW
- Decisions: SW-25, SW-26

### Nexus-Physical-02-04-R012

**Statement.** When a mode request message arrives on the broker, the vehicle gateway shall send the mode request of the CAN matrix within 10 ms.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Physical-02-R022
- Allocated-to: -
- Phase: 2
- Verification: Test The time from the broker message to the frame on the bus
- Realised-by: SW
- Decisions: SW-25, SW-26

### Nexus-Physical-02-04-R013

**Statement.** When an emergency stop message arrives on the broker, the vehicle gateway shall send the emergency stop request of the CAN matrix within 10 ms.

- Function: Nexus-Logical-501-F02
- Derived-from: Nexus-Physical-02-R023
- Allocated-to: -
- Phase: 2
- Verification: Test The time from the broker message to the frame on the bus
- Realised-by: SW
- Decisions: SW-25, SW-26

### Nexus-Physical-02-04-R014

**Statement.** If a motion request message or a mode request message on the broker is older than 0.2 s or has a time of origin in the future, then the vehicle gateway shall discard the message.

- Function: Nexus-Logical-501-F03
- Derived-from: Nexus-Physical-02-R018, Nexus-Physical-02-R022
- Allocated-to: -
- Phase: 2
- Verification: Test A message with an old and with a future time of origin
- Realised-by: SW
- Decisions: SW-27

### Nexus-Physical-02-04-R015

**Statement.** If a motion request message carries a sequence number that the same run of the motion manager has used before, then the vehicle gateway shall discard the motion request message.

- Function: Nexus-Logical-501-F03
- Derived-from: Nexus-Physical-02-R018
- Allocated-to: -
- Phase: 2
- Verification: Test A repeated message
- Realised-by: SW
- Decisions: SW-27

### Nexus-Physical-02-04-R016

**Statement.** When the motion state arrives from the RT-Node, the vehicle gateway shall publish the speed, the steering angle, the mode and the pack voltage on the broker within 10 ms.

- Function: Nexus-Logical-203-F07
- Derived-from: Nexus-Physical-02-R029, Nexus-Physical-02-R030
- Allocated-to: -
- Phase: 2
- Verification: Test The broker messages against a candump
- Realised-by: SW
- Decisions: SW-26, SW-27

### Nexus-Physical-02-04-R017

**Statement.** The vehicle gateway shall publish the mode as a retained message.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Physical-02-R029
- Allocated-to: -
- Phase: 2
- Verification: Test A subscriber that starts late receives the mode
- Realised-by: SW
- Decisions: SW-27

### Nexus-Physical-02-04-R018

**Statement.** If the motion state from the RT-Node is missing for 0.5 s, then the vehicle gateway shall publish the loss of the RT-Node on the broker.

- Function: Nexus-Logical-501-F03
- Derived-from: Nexus-Physical-02-R043
- Allocated-to: -
- Phase: 2
- Verification: Test The RT-Node is switched off
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-02-04-R019

**Statement.** When the RT-Node reports the low pack, the vehicle gateway shall publish the low pack on the broker as a retained message.

- Function: Nexus-Logical-402-F02
- Derived-from: Nexus-Physical-02-R024
- Allocated-to: -
- Phase: 2
- Verification: Test A bench supply in place of the pack
- Realised-by: SW
- Decisions: SW-26

### Nexus-Physical-02-04-R020

**Statement.** When the RT-Node reports the empty pack, the vehicle gateway shall publish the empty pack on the broker as a retained message.

- Function: Nexus-Logical-501-F05
- Derived-from: Nexus-Physical-02-R025
- Allocated-to: -
- Phase: 2
- Verification: Test A bench supply in place of the pack
- Realised-by: SW
- Decisions: SW-26

### Nexus-Physical-02-04-R021

**Statement.** When the RT-Node reports a safe stop or a reset, the vehicle gateway shall publish the reason on the broker as a retained message.

- Function: Nexus-Logical-503-F02
- Derived-from: Nexus-Physical-02-R031
- Allocated-to: -
- Phase: 2
- Verification: Test The reason of each kind of safe stop and of a reset, also at a subscriber that starts late
- Realised-by: SW
- Decisions: SW-26

### Nexus-Physical-02-04-R022

**Statement.** When the faults reported by the RT-Node change, the vehicle gateway shall publish the code of each reported fault on the broker as a retained message.

- Function: Nexus-Logical-503-F02
- Derived-from: Nexus-Physical-02-R032
- Allocated-to: -
- Phase: 2
- Verification: Test The code of each fault, also at a subscriber that starts late, and the empty list after the fault mode
- Realised-by: SW
- Decisions: SW-26

### Nexus-Physical-02-04-R023

**Statement.** When an emergency stop message arrives on the broker, the vehicle gateway shall repeat the emergency stop request of the CAN matrix each 50 ms until the RT-Node reports a mode other than the manual mode.

- Function: Nexus-Logical-501-F02
- Derived-from: Nexus-Physical-02-R036
- Allocated-to: -
- Phase: 2
- Verification: Test The mode is held at manual by a simulated RT-Node
- Realised-by: SW
- Decisions: SW-25, SW-27

### Nexus-Physical-02-04-R024

**Statement.** If the motion state from the RT-Node is missing for 0.5 s, then the vehicle gateway shall publish the mode as unknown.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Physical-02-R029, Nexus-Physical-02-R043
- Allocated-to: -
- Phase: 2
- Verification: Test The RT-Node is switched off
- Realised-by: SW
- Decisions: SW-27

### Nexus-Physical-02-04-R025

**Statement.** When the vehicle gateway connects to the broker, the vehicle gateway shall register a retained message with the mode unknown, which the broker publishes if the connection breaks.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Physical-02-R029
- Allocated-to: -
- Phase: 2
- Verification: Test The vehicle gateway is killed
- Realised-by: SW
- Decisions: SW-27

### Nexus-Physical-02-04-R026

**Statement.** When the RT-Node answers a mode request, the vehicle gateway shall publish the requested mode and the answer, accepted or refused, on the broker within 10 ms.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Physical-02-R022
- Allocated-to: -
- Phase: 2
- Verification: Test An accepted request, and a request for the manual mode refused by a simulated RT-Node
- Realised-by: SW
- Decisions: SW-27, SW-35, SW-36

### Nexus-Physical-02-04-R027

**Statement.** If the RT-Node leaves a mode request without an answer for 0.2 s, then the vehicle gateway shall publish the missing answer on the broker.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Physical-02-R022
- Allocated-to: -
- Phase: 2
- Verification: Test A mode request while the RT-Node is switched off
- Realised-by: SW
- Decisions: SW-27, SW-35, SW-36
