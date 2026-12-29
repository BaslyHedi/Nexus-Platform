# Nexus-Physical-01 - RT-Node: real-time control

System element, level 1. Written to [../system/method.md](../../system/method.md) and [rules.md](../rules.md).

- **Purpose and boundary.** The NUCLEO-H533RE on its carrier boards with the CAN transceiver, and the software in its flash. Its elements, defined in [the node's local view](../../system/physical-architecture.md): MCU board [01-01](../components/Nexus-Physical-01/Nexus-Physical-01-01.md), carrier [01-02](../components/Nexus-Physical-01/Nexus-Physical-01-02.md), transceiver module [01-03](../components/Nexus-Physical-01/Nexus-Physical-01-03.md), bootloader [01-04](../components/Nexus-Physical-01/Nexus-Physical-01-04.md), FBL-Updater [01-05](../components/Nexus-Physical-01/Nexus-Physical-01-05.md), application [01-06](../components/Nexus-Physical-01/Nexus-Physical-01-06.md), LED stick [01-07](../components/Nexus-Physical-01/Nexus-Physical-01-07.md).
- **Interfaces.** The bus [Nexus-Physical-04](Nexus-Physical-04.md); 5 V and the 6 V servo supply from [Nexus-Physical-05](Nexus-Physical-05.md); I2C and PWM to [Nexus-Physical-07](Nexus-Physical-07.md) and [Nexus-Physical-08](Nexus-Physical-08.md), prepared and not driven in Phase 1, driven from Phase 2; SWD to the bench PC.
- **Allocated functions.** See the [allocation](../../system/physical-architecture.md): 401 F1, 503 F4, 504 F1 to F3, and the prepared interfaces of 201 F1 and 202 F1. From Phase 2: 101 F6, 201 F1 to F3, 202 F1 to F3, 203 F1 to F4, F6 and F7, 402 F2, 501 F1 to F5, 503 F2, 504 F4.
- **Modes.** Bootloader idle; bootloader receiving; FBL-Updater running; application running, and in the application from Phase 2 standby, manual, fault.

## Requirements

### Nexus-Physical-01-R001

**Statement.** The node shall run from the 5 V supply of the power element.

- Function: Nexus-Logical-101-F05
- Derived-from: Nexus-Vehicle-R001
- Allocated-to: Nexus-Physical-01-01, Nexus-Physical-01-02
- Phase: 1
- Verification: Integration Nexus-Physical-01-01-R001, Nexus-Physical-01-02-R001

### Nexus-Physical-01-R002

**Statement.** The node shall connect to the bus through an SN65HVD230 transceiver on FDCAN2, with PB12 as receive and PB13 as transmit.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R011
- Allocated-to: Nexus-Physical-01-01, Nexus-Physical-01-02, Nexus-Physical-01-03, Nexus-Physical-01-04, Nexus-Physical-01-06
- Phase: 1
- Verification: Integration Nexus-Physical-01-01-R002, Nexus-Physical-01-02-R002, Nexus-Physical-01-02-R003, Nexus-Physical-01-02-R004, Nexus-Physical-01-03-R001, Nexus-Physical-01-04-R001, Nexus-Physical-01-06-R001
- Decisions: HW-09, HW-22

### Nexus-Physical-01-R003

**Statement.** The node shall terminate the bus at the RT-Node end.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R011
- Allocated-to: Nexus-Physical-01-03
- Phase: 1
- Verification: Integration Nexus-Physical-01-03-R002
- Decisions: HW-09

### Nexus-Physical-01-R004

**Statement.** The node shall publish a heartbeat at the rate set in the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R011
- Allocated-to: Nexus-Physical-01-04, Nexus-Physical-01-05, Nexus-Physical-01-06
- Phase: 1
- Verification: Integration Nexus-Physical-01-04-R014, Nexus-Physical-01-04-R015, Nexus-Physical-01-05-R006, Nexus-Physical-01-06-R002

### Nexus-Physical-01-R005

**Statement.** When the node receives a heartbeat from the Linux-Node, the node shall indicate the reception on an LED.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R011
- Allocated-to: Nexus-Physical-01-06
- Phase: 1
- Verification: Integration Nexus-Physical-01-06-R003

### Nexus-Physical-01-R006

**Statement.** When the node accepts a software-update request, the node shall receive the image over the bus.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Vehicle-R012, Nexus-Vehicle-R013
- Allocated-to: Nexus-Physical-01-04, Nexus-Physical-01-06
- Phase: 1
- Verification: Integration Nexus-Physical-01-04-R002, Nexus-Physical-01-04-R013, Nexus-Physical-01-06-R007

### Nexus-Physical-01-R007

**Statement.** While the node receives an image, the node shall program the image into the application region.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Vehicle-R012, Nexus-Vehicle-R013
- Allocated-to: Nexus-Physical-01-04
- Phase: 1
- Verification: Integration Nexus-Physical-01-04-R003, Nexus-Physical-01-04-R021

### Nexus-Physical-01-R008

**Statement.** When the CRC of the programmed image matches, the node shall start the image.

- Function: Nexus-Logical-504-F01, Nexus-Logical-504-F02
- Derived-from: Nexus-Vehicle-R012, Nexus-Vehicle-R013, Nexus-Vehicle-R015
- Allocated-to: Nexus-Physical-01-04, Nexus-Physical-01-06
- Phase: 1
- Verification: Integration Nexus-Physical-01-04-R004, Nexus-Physical-01-04-R005, Nexus-Physical-01-06-R004

### Nexus-Physical-01-R009

**Statement.** If a download is interrupted, then the node shall remain ready for a new download.

- Function: Nexus-Logical-504-F03
- Derived-from: Nexus-Vehicle-R014
- Allocated-to: Nexus-Physical-01-04
- Phase: 1
- Verification: Integration Nexus-Physical-01-04-R006

### Nexus-Physical-01-R010

**Statement.** If the application region holds no valid image, then the node shall remain ready for a new download.

- Function: Nexus-Logical-504-F03
- Derived-from: Nexus-Vehicle-R015
- Allocated-to: Nexus-Physical-01-04
- Phase: 1
- Verification: Integration Nexus-Physical-01-04-R007

### Nexus-Physical-01-R011

**Statement.** The flash of the node shall hold the bootloader region apart from the application region.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Vehicle-R016
- Allocated-to: Nexus-Physical-01-01, Nexus-Physical-01-04, Nexus-Physical-01-06
- Phase: 1
- Verification: Integration Nexus-Physical-01-01-R003, Nexus-Physical-01-04-R008, Nexus-Physical-01-06-R004

### Nexus-Physical-01-R012

**Statement.** The node shall let an image run from the application region rewrite the bootloader region.

- Function: Nexus-Logical-504-F01
- Derived-from: Nexus-Vehicle-R016
- Allocated-to: Nexus-Physical-01-01, Nexus-Physical-01-04, Nexus-Physical-01-05
- Phase: 1
- Verification: Integration Nexus-Physical-01-01-R003, Nexus-Physical-01-04-R009, Nexus-Physical-01-05-R001, Nexus-Physical-01-05-R002, Nexus-Physical-01-05-R003

### Nexus-Physical-01-R013

**Statement.** The user LED and the LED stick of the node shall show a distinct pattern for each of these states: bootloader idle, bootloader receiving, FBL-Updater running, application running.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Vehicle-R017
- Allocated-to: Nexus-Physical-01-01, Nexus-Physical-01-02, Nexus-Physical-01-04, Nexus-Physical-01-05, Nexus-Physical-01-06, Nexus-Physical-01-07
- Phase: 1
- Verification: Integration Nexus-Physical-01-01-R004, Nexus-Physical-01-02-R009, Nexus-Physical-01-04-R010, Nexus-Physical-01-04-R011, Nexus-Physical-01-05-R004, Nexus-Physical-01-06-R005, Nexus-Physical-01-07-R001, Nexus-Physical-01-07-R002

### Nexus-Physical-01-R014

**Statement.** When asked over the bus, the node shall report the version of each image that the node holds.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Vehicle-R018
- Allocated-to: Nexus-Physical-01-04, Nexus-Physical-01-05, Nexus-Physical-01-06
- Phase: 1
- Verification: Integration Nexus-Physical-01-04-R012, Nexus-Physical-01-04-R016, Nexus-Physical-01-04-R017, Nexus-Physical-01-05-R005, Nexus-Physical-01-05-R007, Nexus-Physical-01-06-R006, Nexus-Physical-01-06-R008
- Decisions: SW-13

### Nexus-Physical-01-R015

**Statement.** The node shall give SWD access through the on-board ST-LINK.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Vehicle-R022
- Allocated-to: Nexus-Physical-01-01
- Phase: 1
- Verification: Integration Nexus-Physical-01-01-R005
- Decisions: MEC-05

### Nexus-Physical-01-R016

**Statement.** The node shall bring out I2C on PB6 and PB7 to the motor driver.

- Function: Nexus-Logical-201-F01
- Derived-from: Nexus-Vehicle-R008
- Allocated-to: Nexus-Physical-01-01, Nexus-Physical-01-02
- Phase: 1
- Verification: Integration Nexus-Physical-01-01-R006, Nexus-Physical-01-02-R005
- Decisions: HW-10, HW-22

### Nexus-Physical-01-R017

**Statement.** The node shall bring out the servo PWM on PC2 through a 1 kΩ series resistor.

- Function: Nexus-Logical-202-F01
- Derived-from: Nexus-Vehicle-R009
- Allocated-to: Nexus-Physical-01-01, Nexus-Physical-01-02
- Phase: 1
- Verification: Integration Nexus-Physical-01-01-R007, Nexus-Physical-01-02-R006
- Decisions: HW-19, HW-21, HW-22

### Nexus-Physical-01-R018

**Statement.** The node shall pass the 6 V servo supply from the UBEC to the servo header.

- Function: Nexus-Logical-101-F05
- Derived-from: Nexus-Vehicle-R009
- Allocated-to: Nexus-Physical-01-02
- Phase: 1
- Verification: Integration Nexus-Physical-01-02-R007, Nexus-Physical-01-02-R008
- Decisions: HW-14, HW-19

### Nexus-Physical-01-R019

**Statement.** When the node receives a speed or steering test request, the node shall send the received value back to the Linux-Node.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R024
- Allocated-to: Nexus-Physical-01-06
- Phase: 1
- Verification: Integration Nexus-Physical-01-06-R009, Nexus-Physical-01-06-R010
- Decisions: SW-15

### Nexus-Physical-01-R020

**Statement.** The node shall publish the test state at the period set in the CAN matrix.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R024
- Allocated-to: Nexus-Physical-01-06
- Phase: 1
- Verification: Integration Nexus-Physical-01-06-R011, Nexus-Physical-01-06-R012, Nexus-Physical-01-06-R013
- Decisions: SW-15

### Nexus-Physical-01-R021

**Statement.** When the node receives a test request of the CAN matrix, the node shall keep the motor commands and the servo command unchanged.

- Function: Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R024
- Allocated-to: Nexus-Physical-01-06
- Phase: 1
- Verification: Integration Nexus-Physical-01-06-R014
- Decisions: SW-15

### Nexus-Physical-01-R022

**Statement.** While an update runs, the node shall report the state of the update in the heartbeat.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Vehicle-R025
- Allocated-to: Nexus-Physical-01-04
- Phase: 1
- Verification: Integration Nexus-Physical-01-04-R018
- Decisions: SW-16

### Nexus-Physical-01-R023

**Statement.** If an update fails, then the node shall report the reason of the failure in the heartbeat.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Vehicle-R026
- Allocated-to: Nexus-Physical-01-04
- Phase: 1
- Verification: Integration Nexus-Physical-01-04-R019
- Decisions: SW-16

### Nexus-Physical-01-R024

**Statement.** When asked for the node info, the node shall report the node name of the CAN matrix.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Vehicle-R018
- Allocated-to: Nexus-Physical-01-04, Nexus-Physical-01-05, Nexus-Physical-01-06
- Phase: 1
- Verification: Integration Nexus-Physical-01-04-R020, Nexus-Physical-01-05-R008, Nexus-Physical-01-06-R015
- Decisions: SW-14

### Nexus-Physical-01-R025

**Statement.** If 3 consecutive starts of the image in the application region fail, then the node shall remain ready for a new download.

- Function: Nexus-Logical-504-F03
- Derived-from: Nexus-Vehicle-R027
- Allocated-to: Nexus-Physical-01-01, Nexus-Physical-01-04, Nexus-Physical-01-05, Nexus-Physical-01-06
- Phase: 1
- Verification: Integration Nexus-Physical-01-01-R008, Nexus-Physical-01-01-R009, Nexus-Physical-01-04-R022, Nexus-Physical-01-04-R023, Nexus-Physical-01-04-R024, Nexus-Physical-01-04-R025, Nexus-Physical-01-05-R009, Nexus-Physical-01-05-R010, Nexus-Physical-01-06-R016, Nexus-Physical-01-06-R017
- Decisions: SW-24

### Nexus-Physical-01-R026

**Statement.** If 3 consecutive starts of the image in the application region fail, then the node shall report the failed starts in the heartbeat.

- Function: Nexus-Logical-503-F04
- Derived-from: Nexus-Vehicle-R028
- Allocated-to: Nexus-Physical-01-04
- Phase: 1
- Verification: Integration Nexus-Physical-01-04-R026
- Decisions: SW-24

### Nexus-Physical-01-R027

**Statement.** While the vehicle is in the manual mode and no safe stop runs, the node shall drive the rear wheels at the speed and in the direction of the last motion request, within the limits of the node.

- Function: Nexus-Logical-203-F02, Nexus-Logical-203-F03, Nexus-Logical-201-F02
- Derived-from: Nexus-Vehicle-R029, Nexus-Vehicle-R030
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The published speed against the request, on the stand and on the floor
- Realised-by: SW
- Decisions: SYS-05, SW-25

### Nexus-Physical-01-R028

**Statement.** While the vehicle is in the manual mode, the node shall set the steering servo to the wheel angle that follows from the curvature of the last motion request.

- Function: Nexus-Logical-203-F02, Nexus-Logical-202-F01
- Derived-from: Nexus-Vehicle-R031, Nexus-Vehicle-R057
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The wheel angle for a curvature of zero and for radii of 0.35, 0.5, 1 and 2 m to each side
- Realised-by: SW
- Decisions: SYS-05, SW-25

### Nexus-Physical-01-R029

**Statement.** The node shall limit the commanded wheel angle to 36 degrees to each side, as the angle of a single wheel in the middle of the front axle.

- Function: Nexus-Logical-202-F02
- Derived-from: Nexus-Vehicle-R031
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test Requests beyond the limit
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R030

**Statement.** The node shall limit the commanded speed to 1.0 m/s.

- Function: Nexus-Logical-203-F04
- Derived-from: Nexus-Vehicle-R032
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A request of 2 m/s
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R031

**Statement.** The node shall limit the increase of the commanded speed to 1.0 m/s in each second.

- Function: Nexus-Logical-203-F04
- Derived-from: Nexus-Vehicle-R033
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A step of the request in the recording
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R032

**Statement.** The node shall take motion requests from the Linux-Node only.

- Function: Nexus-Logical-203-F01
- Derived-from: Nexus-Vehicle-R034
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A motion request sent by the Tester moves nothing
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R033

**Statement.** When the application starts, the node shall enter the standby mode with the speed command at zero.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R035, Nexus-Vehicle-R036, Nexus-Vehicle-R041
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A reset while the wheels turn on the stand
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R034

**Statement.** While the vehicle is in the standby mode without a fault and without an empty pack, when the node receives a request for the manual mode and the last motion request is 0.2 s old at most with a speed of zero, the node shall enter the manual mode.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R037, Nexus-Vehicle-R044
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The mode after requests with a fault, with an empty pack, with the throttle held and without a motion request
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R035

**Statement.** While the vehicle is in the standby mode or in the fault mode and no safe stop runs, the node shall keep the speed command at zero.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R036, Nexus-Vehicle-R044
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test Motion requests in both modes
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R036

**Statement.** If the last motion request is older than 0.2 s in the manual mode, then the node shall start a safe stop.

- Function: Nexus-Logical-501-F03, Nexus-Logical-203-F06
- Derived-from: Nexus-Vehicle-R040, Nexus-Vehicle-R041
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The Linux-Node is halted, and the bus is unplugged
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R037

**Statement.** When the node receives an emergency stop request, the node shall start a safe stop within 0.1 s.

- Function: Nexus-Logical-501-F02, Nexus-Logical-203-F06
- Derived-from: Nexus-Vehicle-R042
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The time from the frame on the bus to the falling speed command
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R038

**Statement.** If the I2C accesses to the motor driver fail for 0.1 s, then the node shall enter the fault mode.

- Function: Nexus-Logical-501-F04
- Derived-from: Nexus-Vehicle-R038
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The I2C lead of the motor driver is unplugged, and SDA is held low, with the time to the fault mode and without a reset of the application
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R039

**Statement.** If a rear wheel stays stationary for 0.5 s against a speed command, then the node shall enter the fault mode.

- Function: Nexus-Logical-501-F04
- Derived-from: Nexus-Vehicle-R038
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A wheel is held on the stand
- Realised-by: SW
- Decisions: SYS-05, HW-13

### Nexus-Physical-01-R040

**Statement.** If the measurement of the pack voltage fails for 1 s, then the node shall enter the fault mode.

- Function: Nexus-Logical-501-F04
- Derived-from: Nexus-Vehicle-R038
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The I2C lead of the INA226 is unplugged
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R041

**Statement.** When the node enters the fault mode, the node shall start a safe stop.

- Function: Nexus-Logical-203-F06, Nexus-Logical-501-F02
- Derived-from: Nexus-Vehicle-R038
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test Each fault is provoked on the stand
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R042

**Statement.** While the vehicle is in the manual mode, when a safe stop ends, the node shall enter the standby mode.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R044
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The mode after each kind of safe stop, with a wheel held and with an emergency stop in the fault mode
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R043

**Statement.** The LED stick of the node shall show a distinct pattern for each of these modes: standby, manual, fault.

- Function: Nexus-Logical-402-F02
- Derived-from: Nexus-Vehicle-R039
- Allocated-to: Nexus-Physical-01-06 (as-is), Nexus-Physical-01-07 (as-is)
- Phase: 2
- Verification: Demo Each pattern is recognised at arm's length
- Realised-by: HW, SW
- Decisions: SYS-05

### Nexus-Physical-01-R044

**Statement.** The node shall measure the pack voltage and the pack current 10 times in each second.

- Function: Nexus-Logical-101-F06
- Derived-from: Nexus-Vehicle-R045, Nexus-Vehicle-R046, Nexus-Vehicle-R047
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The published values against a multimeter
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R045

**Statement.** If the pack voltage stays below 10.5 V for 5 s, then the node shall report the low pack in each motion state.

- Function: Nexus-Logical-101-F06
- Derived-from: Nexus-Vehicle-R045
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A bench supply in place of the pack
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R046

**Statement.** If the pack voltage stays below 9.9 V for 5 s, then the node shall start a safe stop.

- Function: Nexus-Logical-501-F05, Nexus-Logical-203-F06
- Derived-from: Nexus-Vehicle-R046
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A bench supply in place of the pack
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R047

**Statement.** If the pack voltage stays below 9.9 V for 5 s, then the node shall report the empty pack in each motion state until the next power-up.

- Function: Nexus-Logical-501-F05
- Derived-from: Nexus-Vehicle-R047
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A bench supply in place of the pack
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R048

**Statement.** The node shall publish the measured speed, the commanded steering angle, the mode and the pack voltage at the period set in the CAN matrix.

- Function: Nexus-Logical-203-F07, Nexus-Logical-201-F03, Nexus-Logical-202-F03, Nexus-Logical-401-F01
- Derived-from: Nexus-Vehicle-R051, Nexus-Vehicle-R052
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A candump of the bus
- Realised-by: SW
- Decisions: SYS-05, SW-25

### Nexus-Physical-01-R049

**Statement.** When a safe stop starts, the node shall publish the reason of the safe stop.

- Function: Nexus-Logical-503-F02
- Derived-from: Nexus-Vehicle-R053
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The reason of each kind of safe stop
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R050

**Statement.** When the present faults or the stored faults change, the node shall publish the fault state.

- Function: Nexus-Logical-503-F02
- Derived-from: Nexus-Vehicle-R054
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The code of each fault, when it appears, when it is gone and when it is cleared
- Realised-by: SW
- Decisions: SYS-05, SW-35

### Nexus-Physical-01-R051

**Statement.** The node shall keep the calibration values of the speed and of the steering through a power cycle and through a software update.

- Function: Nexus-Logical-504-F04
- Derived-from: Nexus-Vehicle-R056
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test Changed values after a power cycle and after an update
- Realised-by: SW
- Decisions: SW-09

### Nexus-Physical-01-R052

**Statement.** The node shall limit the decrease of the commanded speed to 2.0 m/s in each second.

- Function: Nexus-Logical-203-F04
- Derived-from: Nexus-Vehicle-R043
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test Requests that slow down, and a safe stop, in the recording
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R053

**Statement.** While a safe stop runs, the node shall bring the speed command to zero at the limit of the decrease.

- Function: Nexus-Logical-203-F06
- Derived-from: Nexus-Vehicle-R043
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test Safe stops from the highest speed, forward and backward
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R054

**Statement.** While the vehicle is in the manual mode, when the node receives a request for the standby mode, the node shall start a safe stop.

- Function: Nexus-Logical-501-F01, Nexus-Logical-203-F06
- Derived-from: Nexus-Vehicle-R058
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A request for the standby mode while driving
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R055

**Statement.** While the vehicle is in the fault mode and no safe stop runs, when the node receives a request for the standby mode and each fault is gone, the node shall enter the standby mode.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R063
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A request with the fault present, with the fault removed and during the safe stop
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R056

**Statement.** While a safe stop runs, the node shall ignore each motion request.

- Function: Nexus-Logical-203-F06
- Derived-from: Nexus-Vehicle-R061
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test Motion requests sent during each kind of safe stop
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R057

**Statement.** While the vehicle is in the manual mode or a rear wheel turns, the node shall refuse a software-update request.

- Function: Nexus-Logical-504-F01, Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R060
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A request from the Tester while the wheels turn on the stand
- Realised-by: SW
- Decisions: SYS-05, SW-09, SW-10

### Nexus-Physical-01-R058

**Statement.** When the pack is empty, the node shall refuse each request for the manual mode until the next power-up.

- Function: Nexus-Logical-501-F05, Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R059
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A bench supply in place of the pack, raised again after the stop
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R059

**Statement.** If the control loop of the application stops for 0.2 s, then the node shall reset the application.

- Function: Nexus-Logical-501-F03
- Derived-from: Nexus-Vehicle-R041
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A build whose control loop stops while the bus thread runs
- Realised-by: SW
- Decisions: SYS-05, SW-24

### Nexus-Physical-01-R060

**Statement.** While the pack is low, the LED stick of the node shall show the low pack beside the pattern of the mode.

- Function: Nexus-Logical-402-F02
- Derived-from: Nexus-Vehicle-R045
- Allocated-to: Nexus-Physical-01-06 (as-is), Nexus-Physical-01-07 (as-is)
- Phase: 2
- Verification: Demo The low pack and each mode are recognised together
- Realised-by: HW, SW
- Decisions: SYS-05

### Nexus-Physical-01-R061

**Statement.** The node shall repeat the reason of the last safe stop in each motion state.

- Function: Nexus-Logical-503-F02, Nexus-Logical-203-F07
- Derived-from: Nexus-Vehicle-R053
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The Linux-Node is started after the stop
- Realised-by: SW
- Decisions: SYS-05, SW-25

### Nexus-Physical-01-R062

**Statement.** The node shall take 0.1 s at least to bring the acceleration of the commanded speed from zero to a limit.

- Function: Nexus-Logical-203-F04
- Derived-from: Nexus-Vehicle-R033
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A step of the request in the recording
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R063

**Statement.** The node shall limit the change of the commanded wheel angle to 120 degrees in each second.

- Function: Nexus-Logical-202-F02
- Derived-from: Nexus-Vehicle-R062
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A step of the requested curvature
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R064

**Statement.** The node shall limit the commanded speed so that each rear wheel runs at 1.0 m/s at most.

- Function: Nexus-Logical-203-F04, Nexus-Logical-203-F02
- Derived-from: Nexus-Vehicle-R032
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The wheel speeds at the highest request and the tightest radius
- Realised-by: SW
- Decisions: SYS-05

### Nexus-Physical-01-R065

**Statement.** The node shall report the code of each stored fault in each fault state.

- Function: Nexus-Logical-503-F02
- Derived-from: Nexus-Vehicle-R054
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A wheel is held and released, and the Linux-Node is started after the stop
- Realised-by: SW
- Decisions: SYS-05, SW-35

### Nexus-Physical-01-R066

**Statement.** When the application starts after a reset other than a power-up, the node shall report the reset as the reason of the last safe stop.

- Function: Nexus-Logical-503-F02
- Derived-from: Nexus-Vehicle-R053
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A reset of the RT-Node while the wheels turn on the stand
- Realised-by: SW
- Decisions: SYS-05, SW-24

### Nexus-Physical-01-R067

**Statement.** When the node receives a request for the standby mode, the node shall clear each stored fault that is gone.

- Function: Nexus-Logical-503-F02
- Derived-from: Nexus-Vehicle-R054
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The stored faults after a request, with one fault present and one gone
- Realised-by: SW
- Decisions: SYS-05, SW-35

### Nexus-Physical-01-R068

**Statement.** The node shall accept requests for a mode from the Linux-Node only.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R037, Nexus-Vehicle-R063
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test Each mode requested by the Tester is answered with "not authorized" and leaves the mode as it is
- Realised-by: SW
- Decisions: SYS-05, SW-35

### Nexus-Physical-01-R069

**Statement.** The node shall publish the fault state at the period set in the CAN matrix.

- Function: Nexus-Logical-503-F02
- Derived-from: Nexus-Vehicle-R054
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A candump of the bus, with and without a fault
- Realised-by: SW
- Decisions: SYS-05, SW-35

### Nexus-Physical-01-R070

**Statement.** When the node receives a request for a mode, the node shall answer the request with accepted or refused.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R037, Nexus-Vehicle-R058, Nexus-Vehicle-R063
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test The answer to an accepted request, and to a request refused for each reason
- Realised-by: SW
- Decisions: SYS-05, SW-35, SW-36

### Nexus-Physical-01-R071

**Statement.** While a safe stop runs, the node shall refuse each request for the manual mode.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R061
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test Requests for the manual mode during each kind of safe stop
- Realised-by: SW
- Decisions: SYS-05, SW-35

### Nexus-Physical-01-R072

**Statement.** While the vehicle is in the manual mode, the node shall refuse each request for the manual mode.

- Function: Nexus-Logical-501-F01
- Derived-from: Nexus-Vehicle-R067
- Allocated-to: Nexus-Physical-01-06 (as-is)
- Phase: 2
- Verification: Test A second request for the manual mode while the wheels turn on the stand
- Realised-by: SW
- Decisions: SW-35, SW-37
