# Nexus-Physical-01-05 - FBL-Updater

Software element, level 2, handed over: the repository in the [configuration table](../../system/Nexus-Enabling.md) derives its own software requirements from these and cites their IDs. Written to [../system/method.md](../../../system/method.md) and [rules.md](../../rules.md).

- **Purpose and boundary.** An image whose only job is to rewrite the bootloader region, since a bootloader cannot overwrite itself while it runs.
- **Interfaces.** Started by the bootloader [01-04](Nexus-Physical-01-04.md) like an application, with the start record and the independent watchdog (SW-24); the user LED of the MCU board [01-01](Nexus-Physical-01-01.md) and the LED stick [01-07](Nexus-Physical-01-07.md) through PC12.
- **Allocated functions.** 401 F1, 503 F4, 504 F1 to F3.
- **Modes.** Running.

## Requirements

### Nexus-Physical-01-05-R001

**Statement.** The FBL-Updater shall be an image for the application region.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Physical-01-R012
- Allocated-to: -
- Phase: 1
- Verification: Test T1.2
- Realised-by: SW

### Nexus-Physical-01-05-R002

**Statement.** The FBL-Updater shall rewrite the bootloader region with a new bootloader.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Physical-01-R012
- Allocated-to: -
- Phase: 1
- Verification: Test T1.2
- Realised-by: SW

### Nexus-Physical-01-05-R003

**Statement.** The FBL-Updater shall verify the rewritten bootloader region.

- Function: Nexus-Logical-504-F02
- Derived-from: Nexus-Physical-01-R012
- Allocated-to: -
- Phase: 1
- Verification: Test T1.2
- Realised-by: SW

### Nexus-Physical-01-05-R004

**Statement.** While running, the FBL-Updater shall show the FBL-Updater pattern on the user LED and the LED stick.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R013
- Allocated-to: -
- Phase: 1
- Verification: Test T1.3
- Realised-by: SW

### Nexus-Physical-01-05-R005

**Statement.** When asked over the bus, the FBL-Updater shall report the version record of each image on the node in the version registers of the CAN matrix.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R014
- Allocated-to: -
- Phase: 1
- Verification: Test T1.2
- Realised-by: SW
- Decisions: SW-08, SW-13

### Nexus-Physical-01-05-R006

**Statement.** While running, the FBL-Updater shall publish a Cyphal heartbeat at the rate set in the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Physical-01-R004
- Allocated-to: -
- Phase: 1
- Verification: Test T1.2
- Realised-by: SW
- Decisions: SW-01

### Nexus-Physical-01-05-R007

**Statement.** When asked for the node info, the FBL-Updater shall report the FBL-Updater version as the software version.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R014
- Allocated-to: -
- Phase: 1
- Verification: Test T1.2
- Realised-by: SW
- Decisions: SW-13

### Nexus-Physical-01-05-R008

**Statement.** When asked for the node info, the FBL-Updater shall report the node name of the CAN matrix.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Physical-01-R024
- Allocated-to: -
- Phase: 1
- Verification: Test T1.2
- Realised-by: SW
- Decisions: SW-14

### Nexus-Physical-01-05-R009

**Statement.** While running, the FBL-Updater shall refresh the independent watchdog within the time-out that the bootloader sets.

- Function: Nexus-Logical-504-F03
- Derived-from: Nexus-Physical-01-R025
- Allocated-to: -
- Phase: 1
- Verification: Test T1.2
- Realised-by: SW
- Decisions: SW-24

### Nexus-Physical-01-05-R010

**Statement.** When the FBL-Updater has operated FDCAN2 for 10 s, the FBL-Updater shall clear the start record.

- Function: Nexus-Logical-504-F03
- Derived-from: Nexus-Physical-01-R025
- Allocated-to: -
- Phase: 1
- Verification: Test T1.2
- Realised-by: SW
- Decisions: SW-24
