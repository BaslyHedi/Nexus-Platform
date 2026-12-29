# Nexus-Physical-02-07 - Motion manager

Software element, level 2, handed over: the repository in the [configuration table](../../system/Nexus-Enabling.md) derives its own software requirements from these and cites their IDs. Written to [../system/method.md](../../../system/method.md) and [rules.md](../../rules.md).

- **Purpose and boundary.** The Linux program that decides which source may move the vehicle, times out each source, and publishes one motion request (SW-26). It knows neither the bus nor the link to the remote station.
- **Interfaces.** The broker, over MQTT with Protobuf messages (SW-27, SW-29); the vehicle gateway [02-04](Nexus-Physical-02-04.md) takes the request, the remote gateway [02-11](Nexus-Physical-02-11.md) and the gamepad gateway [02-12](Nexus-Physical-02-12.md) bring the operator.
- **Allocated functions.** 203 F1, 501 F1 and F3.
- **Modes.** Waiting for a request; publishing.

## Requirements

### Nexus-Physical-02-07-R001

**Statement.** While the operator requests motion, a speed of zero included, the motion manager shall publish one motion request on the broker each 50 ms.

- Function: Nexus-Logical-203-F01
- Derived-from: Nexus-Physical-02-R018
- Allocated-to: -
- Phase: 2
- Verification: Test The interval of the messages over 10 minutes
- Realised-by: SW
- Decisions: SW-26, SW-27

### Nexus-Physical-02-07-R002

**Statement.** The motion manager shall give each motion request a sequence number one higher than the sequence number of the previous motion request.

- Function: Nexus-Logical-203-F01
- Derived-from: Nexus-Physical-02-R018
- Allocated-to: -
- Phase: 2
- Verification: Test The numbers in a recording
- Realised-by: SW
- Decisions: SW-27

### Nexus-Physical-02-07-R003

**Statement.** The motion manager shall give each motion request the time of origin of the request that the motion request carries.

- Function: Nexus-Logical-203-F01
- Derived-from: Nexus-Physical-02-R018
- Allocated-to: -
- Phase: 2
- Verification: Test The times in a recording
- Realised-by: SW
- Decisions: SW-27

### Nexus-Physical-02-07-R004

**Statement.** While more than one source requests motion, the motion manager shall publish the request of the operator only.

- Function: Nexus-Logical-203-F01
- Derived-from: Nexus-Physical-02-R019
- Allocated-to: -
- Phase: 2
- Verification: Test Two sources publish different requests
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-02-07-R005

**Statement.** If the last request of the active source is older than 0.2 s, then the motion manager shall end the motion requests.

- Function: Nexus-Logical-501-F03
- Derived-from: Nexus-Physical-02-R020
- Allocated-to: -
- Phase: 2
- Verification: Test A source stops publishing
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-02-07-R006

**Statement.** When the motion manager starts, the motion manager shall wait for a new request of the operator before the first motion request.

- Function: Nexus-Logical-501-F03
- Derived-from: Nexus-Physical-02-R021
- Allocated-to: -
- Phase: 2
- Verification: Test The motion manager is killed while driving on the stand
- Realised-by: SW
- Decisions: SW-30

### Nexus-Physical-02-07-R007

**Statement.** The motion manager shall connect to the broker without a persistent session.

- Function: Nexus-Logical-501-F03
- Derived-from: Nexus-Physical-02-R021
- Allocated-to: -
- Phase: 2
- Verification: Test Requests published while the motion manager is stopped stay unseen
- Realised-by: SW
- Decisions: SW-27

### Nexus-Physical-02-07-R008

**Statement.** When the active source passes the time-out, the motion manager shall publish the requests of another source only after a later report of the standby mode or the fault mode.

- Function: Nexus-Logical-203-F01, Nexus-Logical-501-F03
- Derived-from: Nexus-Physical-02-R035
- Allocated-to: -
- Phase: 2
- Verification: Test The operator falls silent while a second source publishes, with the mode manual and with the mode unknown
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-02-07-R009

**Statement.** While the vehicle is in the manual mode, the motion manager shall publish the requests of only the operator source whose request for the manual mode the RT-Node accepted.

- Function: Nexus-Logical-203-F01
- Derived-from: Nexus-Physical-02-R049
- Allocated-to: -
- Phase: 2
- Verification: Test Two operator sources publish different requests, before and after a restart of one of them
- Realised-by: SW
- Decisions: SW-36, SW-37

### Nexus-Physical-02-07-R010

**Statement.** While the vehicle is in the standby mode and more than one operator source requests motion, the motion manager shall publish the requests of the operator source that requested a mode last.

- Function: Nexus-Logical-203-F01
- Derived-from: Nexus-Physical-02-R049
- Allocated-to: -
- Phase: 2
- Verification: Test The gamepad requests the manual mode while the remote station is connected
- Realised-by: SW
- Decisions: SW-37

### Nexus-Physical-02-07-R011

**Statement.** While the vehicle is in the standby mode and no operator source has requested a mode, the motion manager shall publish the requests of the operator source that requested motion first.

- Function: Nexus-Logical-203-F01
- Derived-from: Nexus-Physical-02-R049
- Allocated-to: -
- Phase: 2
- Verification: Test The gamepad and the remote station are connected after a start, in each order
- Realised-by: SW
- Decisions: SW-37
