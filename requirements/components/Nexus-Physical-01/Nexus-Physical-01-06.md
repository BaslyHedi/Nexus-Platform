# Nexus-Physical-01-06 - Application

Software element, level 2, handed over: the repository in the [configuration table](../../system/Nexus-Enabling.md) derives its own software requirements from these and cites their IDs. Written to [../system/method.md](../../../system/method.md) and [rules.md](../../rules.md).

- **Purpose and boundary.** The minimal Zephyr application the bootloader loads: LED pattern, Cyphal heartbeat, shows what it hears, answers the test messages (SW-15).
- **Interfaces.** Started by the bootloader [01-04](Nexus-Physical-01-04.md), with the start record and the independent watchdog (SW-24); the bus through FDCAN2; the CAN matrix by a pinned tag; the user LED of the MCU board [01-01](Nexus-Physical-01-01.md) and the LED stick [01-07](Nexus-Physical-01-07.md) through PC12.
- **Allocated functions.** 401 F1, 503 F4, 504 F1 and F3.
- **Modes.** Running.

## Requirements

### Nexus-Physical-01-06-R001

**Statement.** The application shall operate FDCAN2 at the bit rate of the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-01-R002
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-01

### Nexus-Physical-01-06-R002

**Statement.** The application shall publish a Cyphal heartbeat at the rate set in the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-01-R004
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-01

### Nexus-Physical-01-06-R003

**Statement.** When the application receives a heartbeat from the Linux-Node, the application shall indicate the reception on an LED.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-01-R005
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW

### Nexus-Physical-01-06-R004

**Statement.** The application shall be linked for the application region of the memory map of the node.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Physical-01-R008, Nexus-Physical-01-R011
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-09

### Nexus-Physical-01-06-R005

**Statement.** While running, the application shall show the application pattern on the user LED and the LED stick.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R013
- Allocated-to: -
- Phase: 1
- Verification: Test T1.3
- Realised-by: SW

### Nexus-Physical-01-06-R006

**Statement.** When asked over the bus, the application shall report the version record of each image on the node in the version registers of the CAN matrix.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R014
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-08, SW-13

### Nexus-Physical-01-06-R007

**Statement.** When the node accepts a software-update request, the application shall hand the request over to the bootloader.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Physical-01-R006
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-01, SW-10

### Nexus-Physical-01-06-R008

**Statement.** When asked for the node info, the application shall report the application version as the software version.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R014
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-13

### Nexus-Physical-01-06-R009

**Statement.** When a test_speed_request message arrives, the application shall publish the received speed in a test_speed_echo message within the period set in the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-01-R019
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-01-06-R010

**Statement.** When a test_steering_request message arrives, the application shall publish the received steering angle in a test_steering_echo message within the period set in the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-01-R019
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-01-06-R011

**Statement.** The application shall publish the test_state message at the period set in the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-01-R020
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-01-06-R012

**Statement.** When started, the application shall set the readiness of the test_state message to STANDBY.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-01-R020
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-01-06-R013

**Statement.** When a test_readiness_command message arrives, the application shall set the readiness of the test_state message to the received readiness.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-01-R020
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-01-06-R014

**Statement.** When a test message of the CAN matrix arrives, the application shall keep the motor commands and the servo command unchanged.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-01-R021
- Allocated-to: -
- Phase: 1
- Verification: Test T2.3
- Realised-by: SW
- Decisions: SW-15

### Nexus-Physical-01-06-R015

**Statement.** When asked for the node info, the application shall report the node name of the CAN matrix.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R024
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-14

### Nexus-Physical-01-06-R016

**Statement.** While running, the application shall refresh the independent watchdog within the time-out that the bootloader sets.

- Function: Nexus-Logical-504-F03
- Derived-from: Nexus-Physical-01-R025
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-24

### Nexus-Physical-01-06-R017

**Statement.** When the application has operated FDCAN2 for 10 s, the application shall clear the start record.

- Function: Nexus-Logical-504-F03
- Derived-from: Nexus-Physical-01-R025
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-24
