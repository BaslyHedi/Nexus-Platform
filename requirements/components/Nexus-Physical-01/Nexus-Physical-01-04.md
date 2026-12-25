# Nexus-Physical-01-04 - Bootloader

Software element, level 2, handed over: the repository in the [configuration table](../../system/Nexus-Enabling.md) derives its own software requirements from these and cites their IDs. Written to [../system/method.md](../../../system/method.md) and [rules.md](../../rules.md).

- **Purpose and boundary.** The resident flash bootloader: bare-metal and small by design ([phases.md](../../../system/phases.md)), unsigned and unencrypted in Phase 1.
- **Interfaces.** The bus through FDCAN2; the application [01-06](Nexus-Physical-01-06.md) and the FBL-Updater [01-05](Nexus-Physical-01-05.md) through the memory map, the hand-off record and the start record (SW-18, SW-24); the CAN matrix by a pinned tag; the user LED of the MCU board [01-01](Nexus-Physical-01-01.md) and the LED stick [01-07](Nexus-Physical-01-07.md) through PC12.
- **Allocated functions.** 401 F1, 503 F4, 504 F1 to F3.
- **Modes.** Idle, also after 3 failed starts of the image in the application region (SW-24); receiving.

## Requirements

### Nexus-Physical-01-04-R001

**Statement.** The bootloader shall operate FDCAN2 at the bit rate of the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-01-R002
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-01

### Nexus-Physical-01-04-R002

**Statement.** When a software-update request arrives, the bootloader shall pull the image from the requesting host by Cyphal file transfer.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Physical-01-R006
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-01

### Nexus-Physical-01-04-R003

**Statement.** When a block of the image arrives, the bootloader shall program the block into the application region.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Physical-01-R007
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW

### Nexus-Physical-01-04-R004

**Statement.** When the application region is programmed, the bootloader shall compute the CRC of the programmed image.

- Function: Nexus-Logical-504-F02
- Derived-from: Nexus-Physical-01-R008
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW

### Nexus-Physical-01-04-R005

**Statement.** When the CRC of the programmed image matches, the bootloader shall jump to the application.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Physical-01-R008
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW

### Nexus-Physical-01-04-R006

**Statement.** If a download is interrupted, then the bootloader shall remain reachable over the bus.

- Function: Nexus-Logical-504-F03
- Derived-from: Nexus-Physical-01-R009
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW

### Nexus-Physical-01-04-R007

**Statement.** If the application region holds no valid image, then the bootloader shall remain reachable over the bus.

- Function: Nexus-Logical-504-F03
- Derived-from: Nexus-Physical-01-R010
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW

### Nexus-Physical-01-04-R008

**Statement.** The bootloader shall reside in the bootloader region of the memory map of the node.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Physical-01-R011
- Allocated-to: -
- Phase: 1
- Verification: Inspection The memory map
- Realised-by: SW
- Decisions: SW-09

### Nexus-Physical-01-04-R009

**Statement.** The bootloader shall download and start the FBL-Updater as an application image.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Physical-01-R012
- Allocated-to: -
- Phase: 1
- Verification: Test T1.2
- Realised-by: SW

### Nexus-Physical-01-04-R010

**Statement.** While idle, the bootloader shall show the idle pattern on the user LED and the LED stick.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R013
- Allocated-to: -
- Phase: 1
- Verification: Test T1.3
- Realised-by: SW

### Nexus-Physical-01-04-R011

**Statement.** While receiving an image, the bootloader shall show the receiving pattern on the user LED and the LED stick.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R013
- Allocated-to: -
- Phase: 1
- Verification: Test T1.3
- Realised-by: SW

### Nexus-Physical-01-04-R012

**Statement.** When asked over the bus, the bootloader shall report the version record of each image on the node in the version registers of the CAN matrix.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R014
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-08, SW-13

### Nexus-Physical-01-04-R013

**Statement.** When the application hands over a software-update request, the bootloader shall pull the image from the host that sent the request by Cyphal file transfer.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Physical-01-R006
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-01, SW-10

### Nexus-Physical-01-04-R014

**Statement.** While running, the bootloader shall publish a Cyphal heartbeat at the rate set in the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-01-R004
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-01

### Nexus-Physical-01-04-R015

**Statement.** While running, the bootloader shall report the software-update mode in the heartbeat.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-01-R004
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-01

### Nexus-Physical-01-04-R016

**Statement.** If the application region holds no valid image, then the bootloader shall report a zero-length string in the application version register.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R014
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-13

### Nexus-Physical-01-04-R017

**Statement.** When asked for the node info, the bootloader shall report the version of the image in the application region as the software version.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R014
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-13

### Nexus-Physical-01-04-R018

**Statement.** While an update runs, the bootloader shall report the state of the update as a status code of the CAN matrix in the heartbeat.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R022
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-16

### Nexus-Physical-01-04-R019

**Statement.** If an update fails, then the bootloader shall report the reason as a status code of the CAN matrix in the heartbeat until the next software-update request.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R023
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-16

### Nexus-Physical-01-04-R020

**Statement.** When asked for the node info, the bootloader shall report the node name of the CAN matrix.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R024
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-14

### Nexus-Physical-01-04-R021

**Statement.** When the bootloader starts a download, the bootloader shall erase the application region before the request for the first block of the image.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Physical-01-R007
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW

### Nexus-Physical-01-04-R022

**Statement.** When the bootloader starts the image in the application region, the bootloader shall count the start in the start record.

- Function: Nexus-Logical-504-F03
- Derived-from: Nexus-Physical-01-R025
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-24

### Nexus-Physical-01-04-R023

**Statement.** When the bootloader starts the image in the application region, the bootloader shall start the independent watchdog with a nominal time-out of 2 s.

- Function: Nexus-Logical-504-F03
- Derived-from: Nexus-Physical-01-R025
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-24

### Nexus-Physical-01-04-R024

**Statement.** If the start record holds 3 unconfirmed starts, then the bootloader shall remain reachable over the bus.

- Function: Nexus-Logical-504-F03
- Derived-from: Nexus-Physical-01-R025
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-24

### Nexus-Physical-01-04-R025

**Statement.** When the CRC of the programmed image matches, the bootloader shall clear the start record.

- Function: Nexus-Logical-504-F03
- Derived-from: Nexus-Physical-01-R025
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-24

### Nexus-Physical-01-04-R026

**Statement.** While the start record holds 3 unconfirmed starts, when the bootloader leaves a reset without a software-update request, the bootloader shall report the status code start_failed of the CAN matrix in the heartbeat until the next software-update request.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R026
- Allocated-to: -
- Phase: 1
- Verification: Test T1.1
- Realised-by: SW
- Decisions: SW-16, SW-24
