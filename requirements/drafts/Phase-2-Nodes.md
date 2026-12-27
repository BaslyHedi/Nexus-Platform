# Phase 2, node and element requirements: DRAFT

**For review, not in force.** Derived from the [vehicle draft](Phase-2-Vehicle.md), with the numbers they would take in the files of the elements. Both
drafts move into those files together with the requirements of the applications, which come next; until then the checker does not read them.

## The values chosen here

| Value | Why |
|---|---|
| **Motion request each 50 ms** | A lost message or two does not stop the vehicle |
| **0.3 s in the Linux-Node, then 0.2 s in the RT-Node** | Together the 0.5 s of R040. The RT-Node needs no message to stop: it stops when the requests end |
| **0.1 s in each node for the emergency stop** | Together the 0.2 s of R042, which leaves nothing for the wireless link itself. To measure |
| **Wheel held for 0.5 s is a fault** | A stalled motor takes 3.2 A per Hiwonder, above the 2.5 A peak of the driver module, so a stall has to end quickly. One second against a new command may be needed if the start is slow |

## The elements of the Linux-Node

Taken from [SW-26](../../decisions/SW-Software-Decisions.md). They get their place on the drawing and their files with the requirements of the applications.

| ID | Application |
|---|---|
| 02-04 | `vehicle-gateway`, grown out of the heartbeat program |
| 02-07 | `motion-manager` |
| 02-08 | `recorder` |
| 02-09 | `odometry` |
| 02-10 | `supervisor` |
| 02-11 | `remote-gateway` |

The Mosquitto broker and Wi-Fi are part of the Linux image, 02-03.

## Open points

| # | Point | Touches |
|---|---|---|
| 1 | **Nobody knows yet whether the motor module stops by itself.** If it keeps turning when the RT-Node is dead, it does not meet 07-R004 and the drive branch needs its own cut-off ([HW-17](../../decisions/HW-Electrical-Decisions.md)). It is the first test to make once the wheels can turn | 07-R004 |
| 2 | Where the calibration values are kept in the flash is not decided. The memory map has no region for them ([SW-09](../../decisions/SW-Software-Decisions.md)) | 01-R051 |
| 3 | The clock of the Linux-Node after a start without a network is not checked. The timestamps of a recording depend on it | 02-R031 to R033 |
| 4 | The Wi-Fi of the board has not been brought up | 02-R026 |

## Nexus-Physical-01, RT-Node

### Nexus-Physical-01-R027

**Statement.** While the vehicle is in the manual mode, the node shall drive the rear wheels at the speed that follows from the last motion request.

- Function: Nexus-Logical-203-F02, Nexus-Logical-203-F03, Nexus-Logical-201-F02
- Derived-from: Nexus-Vehicle-R029, Nexus-Vehicle-R030
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test The published speed against the request, on the stand and on the floor
- Decisions: SYS-05, SW-25

### Nexus-Physical-01-R028

**Statement.** While the vehicle is in the manual mode, the node shall set the steering servo to the wheel angle that follows from the turning radius of the last motion request.

- Function: Nexus-Logical-203-F02, Nexus-Logical-202-F01
- Derived-from: Nexus-Vehicle-R031
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test The wheel angle for requested radii of 0.3, 0.5, 1 and 2 m
- Decisions: SYS-05, SW-25

### Nexus-Physical-01-R029

**Statement.** The node shall limit the commanded wheel angle to 36 degrees to each side.

- Function: Nexus-Logical-202-F02
- Derived-from: Nexus-Vehicle-R031
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test Requests beyond the limit
- Decisions: SYS-05

### Nexus-Physical-01-R030

**Statement.** The node shall limit the commanded speed to 1.0 m/s.

- Function: Nexus-Logical-203-F04
- Derived-from: Nexus-Vehicle-R032
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test A request of 2 m/s
- Decisions: SYS-05

### Nexus-Physical-01-R031

**Statement.** The node shall limit the change of the commanded speed to 1.0 m/s in each second.

- Function: Nexus-Logical-203-F04
- Derived-from: Nexus-Vehicle-R033, Nexus-Vehicle-R043
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test A step of the request, and a safe stop, in the recording
- Decisions: SYS-05

### Nexus-Physical-01-R032

**Statement.** The node shall take motion requests from the Linux-Node only.

- Function: Nexus-Logical-203-F01
- Derived-from: Nexus-Vehicle-R034
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test A motion request sent by the Tester moves nothing
- Decisions: SYS-05

### Nexus-Physical-01-R033

**Statement.** When the application starts, the node shall enter the standby mode with the speed command at zero.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R035, Nexus-Vehicle-R036, Nexus-Vehicle-R041
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test A reset while the wheels turn on the stand
- Decisions: SYS-05

### Nexus-Physical-01-R034

**Statement.** When the node receives a request for the manual mode while no fault is present, the node shall enter the manual mode.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R037, Nexus-Vehicle-R044
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test The mode after requests with and without a fault
- Decisions: SYS-05

### Nexus-Physical-01-R035

**Statement.** While the vehicle is in the standby mode or in the fault mode, the node shall keep the speed command at zero.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R036, Nexus-Vehicle-R044
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test Motion requests in both modes
- Decisions: SYS-05

### Nexus-Physical-01-R036

**Statement.** If the last motion request is older than 0.2 s in the manual mode, then the node shall start a safe stop.

- Function: Nexus-Logical-501-F03, Nexus-Logical-203-F06
- Derived-from: Nexus-Vehicle-R040, Nexus-Vehicle-R041
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test The Linux-Node is halted, and the bus is unplugged
- Decisions: SYS-05

### Nexus-Physical-01-R037

**Statement.** When the node receives an emergency stop request, the node shall start a safe stop within 0.1 s.

- Function: Nexus-Logical-501-F02, Nexus-Logical-203-F06
- Derived-from: Nexus-Vehicle-R042
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test The time from the frame on the bus to the falling speed command
- Decisions: SYS-05

### Nexus-Physical-01-R038

**Statement.** If the motor driver leaves 5 consecutive accesses unanswered, then the node shall enter the fault mode.

- Function: Nexus-Logical-501-F04
- Derived-from: Nexus-Vehicle-R038
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test The I2C lead of the motor driver is unplugged
- Decisions: SYS-05

### Nexus-Physical-01-R039

**Statement.** If a rear wheel stays stationary for 0.5 s against a speed command, then the node shall enter the fault mode.

- Function: Nexus-Logical-501-F04
- Derived-from: Nexus-Vehicle-R038
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test A wheel is held on the stand
- Decisions: SYS-05, HW-13

### Nexus-Physical-01-R040

**Statement.** If the measurement of the pack voltage fails for 1 s, then the node shall enter the fault mode.

- Function: Nexus-Logical-501-F04
- Derived-from: Nexus-Vehicle-R038
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test The I2C lead of the INA226 is unplugged
- Decisions: SYS-05

### Nexus-Physical-01-R041

**Statement.** When the node enters the fault mode, the node shall start a safe stop.

- Function: Nexus-Logical-203-F06, Nexus-Logical-501-F02
- Derived-from: Nexus-Vehicle-R038
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test Each fault is provoked on the stand
- Decisions: SYS-05

### Nexus-Physical-01-R042

**Statement.** When a safe stop ends, the node shall leave the manual mode.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R044
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test The mode after each kind of safe stop
- Decisions: SYS-05

### Nexus-Physical-01-R043

**Statement.** The LED stick of the node shall show a distinct pattern for each of these states: standby mode, manual mode, fault mode, low pack.

- Function: Nexus-Logical-402-F02
- Derived-from: Nexus-Vehicle-R039, Nexus-Vehicle-R045
- Allocated-to: Nexus-Physical-01-06, Nexus-Physical-01-07
- Phase: 2
- Verification: Demo Each pattern is recognised at arm's length
- Decisions: SYS-05

### Nexus-Physical-01-R044

**Statement.** The node shall measure the pack voltage and the pack current 10 times in each second.

- Function: Nexus-Logical-101-F06
- Derived-from: Nexus-Vehicle-R045, Nexus-Vehicle-R046, Nexus-Vehicle-R047
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test The published values against a multimeter
- Decisions: SYS-05

### Nexus-Physical-01-R045

**Statement.** If the pack voltage stays below 10.5 V for 5 s, then the node shall report the low pack to the Linux-Node.

- Function: Nexus-Logical-101-F06
- Derived-from: Nexus-Vehicle-R045
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test A bench supply in place of the pack
- Decisions: SYS-05

### Nexus-Physical-01-R046

**Statement.** If the pack voltage stays below 9.9 V for 5 s, then the node shall start a safe stop.

- Function: Nexus-Logical-501-F05, Nexus-Logical-203-F06
- Derived-from: Nexus-Vehicle-R046
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test A bench supply in place of the pack
- Decisions: SYS-05

### Nexus-Physical-01-R047

**Statement.** If the pack voltage stays below 9.9 V for 5 s, then the node shall report the empty pack to the Linux-Node.

- Function: Nexus-Logical-501-F05
- Derived-from: Nexus-Vehicle-R047
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test A bench supply in place of the pack
- Decisions: SYS-05

### Nexus-Physical-01-R048

**Statement.** The node shall publish the measured speed, the commanded steering angle, the mode and the pack voltage at the period set in the CAN matrix.

- Function: Nexus-Logical-203-F07, Nexus-Logical-201-F03, Nexus-Logical-202-F03, Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R051, Nexus-Vehicle-R052
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test A candump of the bus
- Decisions: SYS-05, SW-25

### Nexus-Physical-01-R049

**Statement.** When a safe stop starts, the node shall publish the reason of the safe stop.

- Function: Nexus-Logical-503-F02
- Derived-from: Nexus-Vehicle-R053
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test The reason of each kind of safe stop
- Decisions: SYS-05

### Nexus-Physical-01-R050

**Statement.** When the node enters the fault mode, the node shall publish the code of the fault.

- Function: Nexus-Logical-503-F02
- Derived-from: Nexus-Vehicle-R054
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test The code of each fault
- Decisions: SYS-05

### Nexus-Physical-01-R051

**Statement.** The node shall keep the calibration values of the speed and of the steering through a power cycle and through a software update.

- Function: Nexus-Logical-504-F04
- Derived-from: Nexus-Vehicle-R056
- Allocated-to: Nexus-Physical-01-06
- Phase: 2
- Verification: Test Changed values after a power cycle and after an update
- Decisions: SW-09

## Nexus-Physical-02, Linux-Node

### Nexus-Physical-02-R018

**Statement.** While the operator requests motion, the node shall send one motion request to the RT-Node each 50 ms.

- Function: Nexus-Logical-203-F01, Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R029, Nexus-Vehicle-R030, Nexus-Vehicle-R031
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

**Statement.** If the last request of the operator is older than 0.3 s, then the node shall end the motion requests to the RT-Node.

- Function: Nexus-Logical-501-F03
- Derived-from: Nexus-Vehicle-R040
- Allocated-to: Nexus-Physical-02-07, Nexus-Physical-02-11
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
- Derived-from: Nexus-Vehicle-R037
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-11
- Phase: 2
- Verification: Test The request on the bus
- Decisions: SYS-05

### Nexus-Physical-02-R023

**Statement.** When the operator requests an emergency stop, the node shall send the emergency stop request to the RT-Node within 0.1 s.

- Function: Nexus-Logical-402-F04, Nexus-Logical-501-F02
- Derived-from: Nexus-Vehicle-R042
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-11
- Phase: 2
- Verification: Test The time from the message of the remote station to the frame on the bus
- Decisions: SYS-05

### Nexus-Physical-02-R024

**Statement.** When the RT-Node reports the low pack, the node shall send a warning to the remote station.

- Function: Nexus-Logical-402-F02, Nexus-Logical-403-F03
- Derived-from: Nexus-Vehicle-R045
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-11
- Phase: 2
- Verification: Test A bench supply in place of the pack
- Decisions: SW-28

### Nexus-Physical-02-R025

**Statement.** When the RT-Node reports the empty pack, the node shall close the recording and power off the operating system within 30 s.

- Function: Nexus-Logical-501-F05
- Derived-from: Nexus-Vehicle-R047
- Allocated-to: Nexus-Physical-02-10, Nexus-Physical-02-08
- Phase: 2
- Verification: Test The file system and the recording after the power-off
- Decisions: SW-30, SW-33

### Nexus-Physical-02-R026

**Statement.** The node shall accept motion requests from the remote station over Wi-Fi.

- Function: Nexus-Logical-403-F01, Nexus-Logical-403-F02, Nexus-Logical-402-F03
- Derived-from: Nexus-Vehicle-R048
- Allocated-to: Nexus-Physical-02-11, Nexus-Physical-02-03
- Phase: 2
- Verification: Demo The vehicle is driven from a laptop
- Decisions: SW-28

### Nexus-Physical-02-R027

**Statement.** If a remote station presents no certificate that the node trusts, then the node shall refuse the connection.

- Function: Nexus-Logical-403-F01
- Derived-from: Nexus-Vehicle-R049
- Allocated-to: Nexus-Physical-02-11
- Phase: 2
- Verification: Test A laptop without a certificate, and one with a foreign certificate
- Decisions: SW-28

### Nexus-Physical-02-R028

**Statement.** The node shall protect the link to the remote station with TLS.

- Function: Nexus-Logical-403-F01
- Derived-from: Nexus-Vehicle-R050
- Allocated-to: Nexus-Physical-02-11
- Phase: 2
- Verification: Test A capture of the Wi-Fi traffic
- Decisions: SW-28

### Nexus-Physical-02-R029

**Statement.** While a remote station is connected, the node shall send the speed, the steering angle, the mode and the pack voltage to the remote station at 5 Hz.

- Function: Nexus-Logical-403-F03, Nexus-Logical-402-F05
- Derived-from: Nexus-Vehicle-R051
- Allocated-to: Nexus-Physical-02-04, Nexus-Physical-02-11
- Phase: 2
- Verification: Test The rate at the laptop
- Decisions: SW-28

### Nexus-Physical-02-R030

**Statement.** The node shall compute the position and the heading of the vehicle from the speed and the steering angle that the RT-Node reports.

- Function: Nexus-Logical-203-F05
- Derived-from: Nexus-Vehicle-R052
- Allocated-to: Nexus-Physical-02-09
- Phase: 2
- Verification: Test A course of known length
- Decisions: SYS-05, SW-26

### Nexus-Physical-02-R031

**Statement.** When the RT-Node reports a safe stop, the node shall record the reason with a timestamp.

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

## Nexus-Physical-05, Power supply and distribution

### Nexus-Physical-05-R013

**Statement.** The INA226 of the element shall give the pack voltage and the pack current to the RT-Node over I2C.

- Function: Nexus-Logical-101-F06
- Derived-from: Nexus-Vehicle-R045, Nexus-Vehicle-R046, Nexus-Vehicle-R047
- Allocated-to: -
- Phase: 2
- Verification: Test The readings against a multimeter
- Realised-by: HW
- Decisions: HW-25

## Nexus-Physical-07, Rear drive

### Nexus-Physical-07-R002

**Statement.** The element shall turn the rear wheels forward and backward at the speed that the RT-Node commands over I2C.

- Function: Nexus-Logical-201-F01
- Derived-from: Nexus-Vehicle-R029, Nexus-Vehicle-R030
- Allocated-to: -
- Phase: 2
- Verification: Test Commands in both directions on the stand
- Realised-by: HW

### Nexus-Physical-07-R003

**Statement.** The element shall give the encoder count of each rear wheel to the RT-Node over I2C.

- Function: Nexus-Logical-201-F03
- Derived-from: Nexus-Vehicle-R030
- Allocated-to: -
- Phase: 2
- Verification: Test The count for 10 turns of a wheel by hand
- Realised-by: HW

### Nexus-Physical-07-R004

**Statement.** If the commands of the RT-Node end, then the element shall stop the rear wheels within 0.5 s.

- Function: Nexus-Logical-201-F01, Nexus-Logical-501-F03
- Derived-from: Nexus-Vehicle-R041
- Allocated-to: -
- Phase: 2
- Verification: Test The 5 V of the RT-Node is cut while the wheels turn on the stand
- Realised-by: HW
- Decisions: HW-17

## Nexus-Physical-08, Steering actuator

### Nexus-Physical-08-R002

**Statement.** The element shall turn the front wheels up to 36 degrees to each side in response to the servo PWM.

- Function: Nexus-Logical-202-F01
- Derived-from: Nexus-Vehicle-R031
- Allocated-to: -
- Phase: 2
- Verification: Test The wheel angle over the pulse width
- Realised-by: HW
