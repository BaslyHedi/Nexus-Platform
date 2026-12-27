# Nexus-Physical-02-08 - Recorder

Software element, level 2, handed over: the repository in the [configuration table](../../system/Nexus-Enabling.md) derives its own software requirements from these and cites their IDs. Written to [../system/method.md](../../../system/method.md) and [rules.md](../../rules.md).

- **Purpose and boundary.** The Linux program that writes each message of the applications to a file, to explain a stop or a fault, to tune the control and to replay a drive (SW-26, SW-33).
- **Interfaces.** The broker, over MQTT with Protobuf messages (SW-27, SW-29); the SD card [02-02](Nexus-Physical-02-02.md).
- **Allocated functions.** 501 F5, 503 F3.
- **Modes.** Recording; closed after an empty pack.

## Requirements

### Nexus-Physical-02-08-R001

**Statement.** The recorder shall write each message that the applications publish on the broker to an MCAP file, with the topic and the time of arrival.

- Function: Nexus-Logical-503-F03
- Derived-from: Nexus-Physical-02-R031, Nexus-Physical-02-R032, Nexus-Physical-02-R033
- Allocated-to: -
- Phase: 2
- Verification: Test A recording against the counters of the messages
- Realised-by: SW
- Decisions: SW-33

### Nexus-Physical-02-08-R002

**Statement.** The recorder shall write the Protobuf definition of each recorded message type to each MCAP file.

- Function: Nexus-Logical-503-F03
- Derived-from: Nexus-Physical-02-R033
- Allocated-to: -
- Phase: 2
- Verification: Test A recording opened on a PC without the definitions
- Realised-by: SW
- Decisions: SW-29, SW-33

### Nexus-Physical-02-08-R003

**Statement.** When the recorder starts, the recorder shall open a new MCAP file.

- Function: Nexus-Logical-503-F03
- Derived-from: Nexus-Physical-02-R033
- Allocated-to: -
- Phase: 2
- Verification: Test Two starts give two files
- Realised-by: SW
- Decisions: SW-33

### Nexus-Physical-02-08-R004

**Statement.** The recorder shall write each message to the SD card within 1 s after the arrival of the message.

- Function: Nexus-Logical-503-F03
- Derived-from: Nexus-Physical-02-R031, Nexus-Physical-02-R032, Nexus-Physical-02-R033
- Allocated-to: -
- Phase: 2
- Verification: Test The last message in a recording after a power cut
- Realised-by: SW
- Decisions: SW-33

### Nexus-Physical-02-08-R005

**Statement.** When the recordings exceed the size limit of the configuration, the recorder shall delete the oldest recording first.

- Function: Nexus-Logical-503-F03
- Derived-from: Nexus-Physical-02-R034
- Allocated-to: -
- Phase: 2
- Verification: Test A small limit
- Realised-by: SW
- Decisions: SW-33

### Nexus-Physical-02-08-R006

**Statement.** When the empty pack is published on the broker, the recorder shall close the MCAP file within 2 s.

- Function: Nexus-Logical-501-F05, Nexus-Logical-503-F03
- Derived-from: Nexus-Physical-02-R025
- Allocated-to: -
- Phase: 2
- Verification: Test The file after a shutdown on an empty pack
- Realised-by: SW
- Decisions: SW-33
