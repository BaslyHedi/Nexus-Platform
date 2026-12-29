# Nexus-Physical-02 - Linux-Node: high-level compute

System element, level 1. Written to [../system/method.md](../../system/method.md) and [rules.md](../rules.md).

- **Purpose and boundary.** The FRDM-IMX91S with its SD card and the Linux software. Its elements, defined in [the node's local view](../../system/physical-architecture.md): FRDM board [02-01](../components/Nexus-Physical-02/Nexus-Physical-02-01.md), SD card [02-02](../components/Nexus-Physical-02/Nexus-Physical-02-02.md), Linux image [02-03](../components/Nexus-Physical-02/Nexus-Physical-02-03.md), vehicle gateway [02-04](../components/Nexus-Physical-02/Nexus-Physical-02-04.md), flashing client [02-05](../components/Nexus-Physical-02/Nexus-Physical-02-05.md), test applications [02-06](../components/Nexus-Physical-02/Nexus-Physical-02-06.md); from Phase 2 motion manager [02-07](../components/Nexus-Physical-02/Nexus-Physical-02-07.md), recorder [02-08](../components/Nexus-Physical-02/Nexus-Physical-02-08.md), odometry [02-09](../components/Nexus-Physical-02/Nexus-Physical-02-09.md), supervisor [02-10](../components/Nexus-Physical-02/Nexus-Physical-02-10.md), remote gateway [02-11](../components/Nexus-Physical-02/Nexus-Physical-02-11.md), gamepad gateway [02-12](../components/Nexus-Physical-02/Nexus-Physical-02-12.md).
- **Interfaces.** The bus [Nexus-Physical-04](Nexus-Physical-04.md); 5 V by USB-C from [Nexus-Physical-05](Nexus-Physical-05.md); the UART console to the bench PC; from Phase 2 Wi-Fi to the remote station and Bluetooth Low Energy to the gamepad.
- **Allocated functions.** See the [allocation](../../system/physical-architecture.md): 401 F1, 501 F1, 503 F3 and F4, 504 F1. From Phase 2: 203 F1 and F5, 402 F2 to F5, 403 F1 to F3, 501 F2, F3 and F5, 503 F2.
- **Modes.** Booting; running; off.

## Requirements

### Nexus-Physical-02-R001

**Statement.** The node shall run from the 5 V supply of the power element.

- Function: Nexus-Logical-101-F05
- Derived-from: Nexus-Vehicle-R001
- Allocated-to: Nexus-Physical-02-01
- Phase: 1
- Verification: Integration Nexus-Physical-02-01-R001
- Decisions: HW-02

### Nexus-Physical-02-R002

**Statement.** The node shall connect to the bus through the on-board transceiver, on pins 8 and 10 of the 2x5 header.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R011
- Allocated-to: Nexus-Physical-02-01, Nexus-Physical-02-03
- Phase: 1
- Verification: Integration Nexus-Physical-02-01-R002, Nexus-Physical-02-03-R001
- Decisions: HW-09

### Nexus-Physical-02-R003

**Statement.** The node shall terminate the bus at the Linux-Node end.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R011
- Allocated-to: Nexus-Physical-02-01
- Phase: 1
- Verification: Integration Nexus-Physical-02-01-R003
- Decisions: HW-09

### Nexus-Physical-02-R004

**Statement.** The node shall publish a heartbeat at the rate set in the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R011
- Allocated-to: Nexus-Physical-02-04
- Phase: 1
- Verification: Integration Nexus-Physical-02-04-R001

### Nexus-Physical-02-R005

**Statement.** When the node receives a heartbeat from the RT-Node, the node shall log the heartbeat.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R011
- Allocated-to: Nexus-Physical-02-04
- Phase: 1
- Verification: Integration Nexus-Physical-02-04-R002

### Nexus-Physical-02-R006

**Statement.** When the bootloader of the RT-Node requests an image, the node shall serve the image.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Vehicle-R013
- Allocated-to: Nexus-Physical-02-05, Nexus-Physical-02-03
- Phase: 1
- Verification: Integration Nexus-Physical-02-03-R006, Nexus-Physical-02-05-R001, Nexus-Physical-02-05-R002, Nexus-Physical-02-05-R003

### Nexus-Physical-02-R007

**Statement.** When the node powers up, the node shall boot from the SD card.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R019
- Allocated-to: Nexus-Physical-02-01, Nexus-Physical-02-02, Nexus-Physical-02-03
- Phase: 1
- Verification: Integration Nexus-Physical-02-01-R004, Nexus-Physical-02-01-R006, Nexus-Physical-02-02-R001, Nexus-Physical-02-03-R002

### Nexus-Physical-02-R008

**Statement.** The image of the node shall carry each released application.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Vehicle-R019
- Allocated-to: Nexus-Physical-02-03
- Phase: 1
- Verification: Integration Nexus-Physical-02-03-R003

### Nexus-Physical-02-R009

**Statement.** When asked on the console, each program of the node shall report the name and the version of the program.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Vehicle-R018
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-05, Nexus-Physical-02-06
- Phase: 1
- Verification: Integration Nexus-Physical-02-04-R003, Nexus-Physical-02-05-R004, Nexus-Physical-02-06-R001

### Nexus-Physical-02-R010

**Statement.** The node shall present the CAN controller as a SocketCAN interface.

- Function: Nexus-Logical-503-F03
- Derived-from: Nexus-Vehicle-R023
- Allocated-to: Nexus-Physical-02-03
- Phase: 1
- Verification: Integration Nexus-Physical-02-03-R004

### Nexus-Physical-02-R011

**Statement.** The node shall record the bus traffic with candump, with a timestamp for each frame.

- Function: Nexus-Logical-503-F03
- Derived-from: Nexus-Vehicle-R023
- Allocated-to: Nexus-Physical-02-03
- Phase: 1
- Verification: Integration Nexus-Physical-02-03-R005

### Nexus-Physical-02-R012

**Statement.** The UART console of the node shall be reachable through the USB-C debug port.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Vehicle-R022
- Allocated-to: Nexus-Physical-02-01
- Phase: 1
- Verification: Integration Nexus-Physical-02-01-R005
- Decisions: MEC-05

### Nexus-Physical-02-R013

**Statement.** When an update is started on the console, the node shall send a software-update request to the RT-Node.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Vehicle-R013
- Allocated-to: Nexus-Physical-02-05
- Phase: 1
- Verification: Integration Nexus-Physical-02-05-R005
- Decisions: SW-01

### Nexus-Physical-02-R014

**Statement.** The node shall publish each test request of the CAN matrix at the period set in the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R024
- Allocated-to: Nexus-Physical-02-04
- Phase: 1
- Verification: Integration Nexus-Physical-02-04-R004, Nexus-Physical-02-04-R005, Nexus-Physical-02-04-R006
- Decisions: SW-15

### Nexus-Physical-02-R015

**Statement.** The node shall check each value that the RT-Node sends back against the value sent.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R024
- Allocated-to: Nexus-Physical-02-04
- Phase: 1
- Verification: Integration Nexus-Physical-02-04-R007, Nexus-Physical-02-04-R008
- Decisions: SW-15

### Nexus-Physical-02-R016

**Statement.** When the node receives the test state from the RT-Node, the node shall log the test state.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R024
- Allocated-to: Nexus-Physical-02-04
- Phase: 1
- Verification: Integration Nexus-Physical-02-04-R009
- Decisions: SW-15

### Nexus-Physical-02-R017

**Statement.** When asked for the node info, the node shall report the node name of the CAN matrix.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Vehicle-R018
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-05
- Phase: 1
- Verification: Integration Nexus-Physical-02-04-R010, Nexus-Physical-02-05-R006
- Decisions: SW-14

### Nexus-Physical-02-R018

**Statement.** While the operator requests motion, a speed of zero included, the node shall send one motion request to the RT-Node each 50 ms.

- Function: Nexus-Logical-203-F01, Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R029, Nexus-Vehicle-R030, Nexus-Vehicle-R031, Nexus-Vehicle-R057
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-07
- Phase: 2
- Verification: Test A candump while driving
- Decisions: SYS-05, SW-25

### Nexus-Physical-02-R019

**Statement.** While more than one source requests motion, the node shall pass on the request of the operator only.

- Function: Nexus-Logical-203-F01
- Derived-from: Nexus-Vehicle-R034
- Allocated-to: Nexus-Physical-02-07
- Phase: 2
- Verification: Test Two sources publish different requests
- Decisions: SYS-05, SW-26

### Nexus-Physical-02-R020

**Statement.** If the last request of the active source is older than 0.2 s, then the node shall end the motion requests to the RT-Node.

- Function: Nexus-Logical-501-F03
- Derived-from: Nexus-Vehicle-R040
- Allocated-to: Nexus-Physical-02-07, Nexus-Physical-02-11 (as-is)
- Phase: 2
- Verification: Test The wireless link is cut
- Decisions: SYS-05, SW-28

### Nexus-Physical-02-R021

**Statement.** When a program of the node restarts, the node shall send a motion request only after a new request of the operator.

- Function: Nexus-Logical-501-F03
- Derived-from: Nexus-Vehicle-R041
- Allocated-to: Nexus-Physical-02-07
- Phase: 2
- Verification: Test Each program is killed while driving on the stand
- Decisions: SW-27, SW-30

### Nexus-Physical-02-R022

**Statement.** When the operator requests a mode, the node shall send the mode request to the RT-Node.

- Function: Nexus-Logical-402-F04, Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R037, Nexus-Vehicle-R058, Nexus-Vehicle-R063
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-11 (as-is), Nexus-Physical-02-12
- Phase: 2
- Verification: Test The request on the bus
- Decisions: SYS-05

### Nexus-Physical-02-R023

**Statement.** When the operator requests an emergency stop, the node shall send the emergency stop request to the RT-Node within 0.1 s.

- Function: Nexus-Logical-402-F04, Nexus-Logical-501-F02
- Derived-from: Nexus-Vehicle-R042
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-11 (as-is), Nexus-Physical-02-12
- Phase: 2
- Verification: Test The time from the message of the remote station to the frame on the bus
- Decisions: SYS-05

### Nexus-Physical-02-R024

**Statement.** When the RT-Node reports the low pack, the node shall send a warning to the remote station.

- Function: Nexus-Logical-402-F02, Nexus-Logical-403-F03
- Derived-from: Nexus-Vehicle-R045
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-11 (as-is)
- Phase: 2
- Verification: Test A bench supply in place of the pack
- Decisions: SW-28

### Nexus-Physical-02-R025

**Statement.** When the RT-Node reports the empty pack, the node shall close the recording and power off the operating system within 30 s.

- Function: Nexus-Logical-501-F05
- Derived-from: Nexus-Vehicle-R047
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-08, Nexus-Physical-02-10 (as-is)
- Phase: 2
- Verification: Test The file system and the recording after the power-off
- Decisions: SW-30, SW-33

### Nexus-Physical-02-R026

**Statement.** The node shall accept motion requests from the remote station over Wi-Fi.

- Function: Nexus-Logical-403-F01, Nexus-Logical-403-F02, Nexus-Logical-402-F03
- Derived-from: Nexus-Vehicle-R048
- Allocated-to: Nexus-Physical-02-11 (as-is), Nexus-Physical-02-03 (as-is)
- Phase: 2
- Verification: Demo The vehicle is driven from a laptop
- Realised-by: SW
- Decisions: SW-28

### Nexus-Physical-02-R027

**Statement.** If a remote station presents no certificate that the node trusts, then the node shall refuse the connection.

- Function: Nexus-Logical-403-F01
- Derived-from: Nexus-Vehicle-R049
- Allocated-to: Nexus-Physical-02-11 (as-is)
- Phase: 2
- Verification: Test A laptop without a certificate, and one with a foreign certificate
- Realised-by: SW
- Decisions: SW-28

### Nexus-Physical-02-R028

**Statement.** The node shall protect the link to the remote station with TLS.

- Function: Nexus-Logical-403-F01
- Derived-from: Nexus-Vehicle-R050
- Allocated-to: Nexus-Physical-02-11 (as-is)
- Phase: 2
- Verification: Test A capture of the Wi-Fi traffic
- Realised-by: SW
- Decisions: SW-28

### Nexus-Physical-02-R029

**Statement.** While a remote station is connected, the node shall send the speed, the steering angle, the mode and the pack voltage to the remote station at 5 Hz.

- Function: Nexus-Logical-403-F03, Nexus-Logical-402-F05
- Derived-from: Nexus-Vehicle-R051
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-11 (as-is)
- Phase: 2
- Verification: Test The rate at the laptop
- Decisions: SW-28

### Nexus-Physical-02-R030

**Statement.** The node shall compute the position and the heading of the vehicle from the speed and the steering angle that the RT-Node reports.

- Function: Nexus-Logical-203-F05
- Derived-from: Nexus-Vehicle-R052
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-09 (as-is)
- Phase: 2
- Verification: Test A course of known length
- Decisions: SYS-05, SW-26

### Nexus-Physical-02-R031

**Statement.** When the RT-Node reports a safe stop or a reset, the node shall record the reason with a timestamp.

- Function: Nexus-Logical-503-F02, Nexus-Logical-503-F03
- Derived-from: Nexus-Vehicle-R053
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-08
- Phase: 2
- Verification: Test The reasons in a recording
- Decisions: SW-33

### Nexus-Physical-02-R032

**Statement.** When the RT-Node reports a fault, the node shall record the code of the fault with a timestamp.

- Function: Nexus-Logical-503-F02, Nexus-Logical-503-F03
- Derived-from: Nexus-Vehicle-R054
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-08
- Phase: 2
- Verification: Test The codes in a recording
- Decisions: SW-33

### Nexus-Physical-02-R033

**Statement.** The node shall record each message that the applications publish on the broker, with a timestamp.

- Function: Nexus-Logical-503-F03
- Derived-from: Nexus-Vehicle-R055
- Allocated-to: Nexus-Physical-02-08
- Phase: 2
- Verification: Test The recording against the counters of the messages
- Decisions: SW-27, SW-33

### Nexus-Physical-02-R034

**Statement.** When the recordings exceed the size limit, the node shall delete the oldest recording first.

- Function: Nexus-Logical-503-F03
- Derived-from: Nexus-Vehicle-R055
- Allocated-to: Nexus-Physical-02-08
- Phase: 2
- Verification: Test A small limit
- Decisions: SW-33

### Nexus-Physical-02-R035

**Statement.** When the active source falls silent, the node shall pass on another source only after the RT-Node has reported the standby mode or the fault mode.

- Function: Nexus-Logical-203-F01, Nexus-Logical-501-F03
- Derived-from: Nexus-Vehicle-R034, Nexus-Vehicle-R040
- Allocated-to: Nexus-Physical-02-07
- Phase: 2
- Verification: Test The operator falls silent while a second source publishes, also with the vehicle gateway killed at that moment
- Decisions: SYS-05, SW-26

### Nexus-Physical-02-R036

**Statement.** When the operator requests an emergency stop, the node shall repeat the emergency stop request each 50 ms until the RT-Node reports a mode other than the manual mode.

- Function: Nexus-Logical-501-F02
- Derived-from: Nexus-Vehicle-R042
- Allocated-to: Nexus-Physical-02-04
- Phase: 2
- Verification: Test The first request is suppressed on the bus
- Decisions: SYS-05, SW-27

### Nexus-Physical-02-R037

**Statement.** While a remote station is connected, the node shall send a time stamp of the node to the remote station each 50 ms.

- Function: Nexus-Logical-403-F01, Nexus-Logical-501-F03
- Derived-from: Nexus-Vehicle-R040
- Allocated-to: Nexus-Physical-02-11 (as-is)
- Phase: 2
- Verification: Test The interval at the laptop
- Realised-by: SW
- Decisions: SW-28

### Nexus-Physical-02-R038

**Statement.** If a motion request or a mode request of the remote station returns a time stamp older than 0.2 s or later than the clock of the node, then the node shall discard the request.

- Function: Nexus-Logical-403-F02, Nexus-Logical-501-F03
- Derived-from: Nexus-Vehicle-R040
- Allocated-to: Nexus-Physical-02-11 (as-is)
- Phase: 2
- Verification: Test A link that holds messages back for 1 s, and a time stamp from before a restart of the node
- Realised-by: SW
- Decisions: SW-28

### Nexus-Physical-02-R039

**Statement.** The node shall pass on each request of the remote station once.

- Function: Nexus-Logical-403-F02, Nexus-Logical-501-F03
- Derived-from: Nexus-Vehicle-R040
- Allocated-to: Nexus-Physical-02-11 (as-is)
- Phase: 2
- Verification: Test The count of requests before and after the remote gateway
- Realised-by: SW
- Decisions: SW-28

### Nexus-Physical-02-R040

**Statement.** The broker of the node shall accept connections from programs of the node only.

- Function: Nexus-Logical-403-F01
- Derived-from: Nexus-Vehicle-R049
- Allocated-to: Nexus-Physical-02-03 (as-is)
- Phase: 2
- Verification: Test A connection attempt from the laptop
- Realised-by: SW
- Decisions: SW-27

### Nexus-Physical-02-R041

**Statement.** If a program of the node ends or stops answering the software watchdog, then the node shall restart the program.

- Function: Nexus-Logical-501-F03
- Derived-from: Nexus-Vehicle-R041
- Allocated-to: Nexus-Physical-02-03 (as-is)
- Phase: 2
- Verification: Test Each program is killed, and halted
- Realised-by: SW
- Decisions: SW-30

### Nexus-Physical-02-R042

**Statement.** When the node starts, the broker of the node shall start without the messages of the run before.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R037
- Allocated-to: Nexus-Physical-02-03 (as-is)
- Phase: 2
- Verification: Test The retained messages after a restart
- Realised-by: SW
- Decisions: SW-27

### Nexus-Physical-02-R043

**Statement.** If the motion state of the RT-Node is missing for 0.5 s, then the node shall record the loss of the RT-Node with a timestamp.

- Function: Nexus-Logical-503-F02, Nexus-Logical-503-F03
- Derived-from: Nexus-Vehicle-R054
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-08
- Phase: 2
- Verification: Test The RT-Node is switched off
- Decisions: SYS-05, SW-33

### Nexus-Physical-02-R044

**Statement.** The node shall accept motion requests from a gamepad over Bluetooth Low Energy.

- Function: Nexus-Logical-402-F03
- Derived-from: Nexus-Vehicle-R064
- Allocated-to: Nexus-Physical-02-03, Nexus-Physical-02-12
- Phase: 2
- Verification: Demo The vehicle is driven with the gamepad
- Decisions: SW-37

### Nexus-Physical-02-R045

**Statement.** If a gamepad without a pairing asks for a connection, then the node shall refuse the connection.

- Function: Nexus-Logical-402-F03
- Derived-from: Nexus-Vehicle-R065
- Allocated-to: Nexus-Physical-02-03 (as-is)
- Phase: 2
- Verification: Test A second gamepad of the same type, never paired
- Realised-by: SW
- Decisions: SW-37

### Nexus-Physical-02-R046

**Statement.** The node shall pair with a gamepad only on a command at the console.

- Function: Nexus-Logical-402-F03
- Derived-from: Nexus-Vehicle-R065
- Allocated-to: Nexus-Physical-02-03 (as-is)
- Phase: 2
- Verification: Test A gamepad in pairing mode beside the running node
- Realised-by: SW
- Decisions: SW-37

### Nexus-Physical-02-R047

**Statement.** The node shall take the input of a gamepad over an encrypted link only.

- Function: Nexus-Logical-402-F03
- Derived-from: Nexus-Vehicle-R066
- Allocated-to: Nexus-Physical-02-03 (as-is)
- Phase: 2
- Verification: Test A capture of the Bluetooth traffic
- Realised-by: SW
- Decisions: SW-37

### Nexus-Physical-02-R048

**Statement.** If the link to the gamepad is lost while the gamepad is the active source, then the node shall send the emergency stop request to the RT-Node within 0.3 s after the last packet of the gamepad.

- Function: Nexus-Logical-501-F02, Nexus-Logical-501-F03
- Derived-from: Nexus-Vehicle-R040
- Allocated-to: Nexus-Physical-02-03, Nexus-Physical-02-12
- Phase: 2
- Verification: Test The battery of the gamepad is removed while the wheels turn on the stand
- Decisions: SW-37, SYS-05

### Nexus-Physical-02-R049

**Statement.** While the vehicle is in the manual mode, the node shall pass on the motion requests of only the operator source whose request for the manual mode the RT-Node accepted.

- Function: Nexus-Logical-203-F01
- Derived-from: Nexus-Vehicle-R067
- Allocated-to: Nexus-Physical-02-07, Nexus-Physical-02-12
- Phase: 2
- Verification: Test The gamepad and the remote station publish different requests
- Decisions: SW-37, SYS-05

### Nexus-Physical-02-R050

**Statement.** When the active source changes, the node shall pass on the motion requests of the new source only after a motion request of the new source with a speed of zero.

- Function: Nexus-Logical-203-F01, Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R037
- Allocated-to: Nexus-Physical-02-07 (as-is)
- Phase: 2
- Verification: Test The gamepad requests the manual mode with the stick held, while the remote station requests a speed of zero
- Realised-by: SW
- Decisions: SW-37, SYS-05
