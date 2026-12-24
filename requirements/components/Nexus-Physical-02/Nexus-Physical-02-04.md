# Nexus-Physical-02-04 - Heartbeat program

Software element, level 2, handed over: the repository in the [configuration table](../../system/Nexus-Enabling.md) derives its own software requirements from these and cites their IDs. Written to [../system/method.md](../../../system/method.md) and [rules.md](../../rules.md).

- **Purpose and boundary.** The Linux program that publishes the Linux-Node's heartbeat and logs the RT-Node's. It also sends the test messages and checks the echoes (SW-15).
- **Interfaces.** The bus through SocketCAN; the CAN matrix by a pinned tag.
- **Allocated functions.** 401 F1, 503 F4.
- **Modes.** Running.

## Requirements

### Nexus-Physical-02-04-R001

**Statement.** The heartbeat program shall publish a Cyphal heartbeat at the rate set in the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R004
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-01

### Nexus-Physical-02-04-R002

**Statement.** When the heartbeat program receives a heartbeat from the RT-Node, the heartbeat program shall log the heartbeat.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R005
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW

### Nexus-Physical-02-04-R003

**Statement.** When asked on the console, the heartbeat program shall print the name and the version of the heartbeat program.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-02-R009
- Allocated-to: -
- Phase: 1
- Verification: Test T2.1
- Realised-by: SW

### Nexus-Physical-02-04-R004

**Statement.** The heartbeat program shall publish the test_readiness_command, test_speed_request and test_steering_request messages at the periods set in the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R014
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-02-04-R005

**Statement.** The heartbeat program shall give each test_speed_request and test_steering_request message a value different from the value of the previous message.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R014
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-02-04-R006

**Statement.** When the operator gives a readiness on the console, the heartbeat program shall send the readiness in the test_readiness_command message.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R014
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-02-04-R007

**Statement.** When the echo of a test request arrives with the value sent, the heartbeat program shall log the time between the request and the echo.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R015
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-02-04-R008

**Statement.** If a speed or steering test request passes the period set in the CAN matrix without an echo of the value sent, then the heartbeat program shall log an echo error.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R015
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-02-04-R009

**Statement.** When a test_state message arrives, the heartbeat program shall log the readiness and the health of the message.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-02-R016
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-02-04-R010

**Statement.** When asked for the node info, the heartbeat program shall report the node name of the CAN matrix.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-02-R017
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-14
