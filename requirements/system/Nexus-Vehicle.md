# Nexus-Vehicle - NEXUS vehicle

System-of-interest, level 0. Its requirements are the system requirements, written as a black box. Written to [../system/method.md](../../system/method.md) and [rules.md](../rules.md).

- **Purpose and boundary.** The assembled vehicle, inside the system boundary of both [architecture](../../system/renders/Nexus-Platform-Logical-Architecture.svg) [views](../../system/renders/Nexus-Platform-Physical-Architecture.svg). It names no element of its own.
- **Interfaces.** Operator, charger, environment, and a PC with the USB-CAN adapter at the diagnostic port (test equipment, part of the enabling system). The remote station and, as an option, a gamepad, from Phase 2, each over a wireless link.
- **Allocated functions.** All functions of the logical view; Phases 1 and 2 use those listed in the [allocation](../../system/physical-architecture.md).
- **Modes.** Unpowered; computing only (logic switch on); drive and computing (both switches on). From Phase 2, with the computing on: standby, manual, fault. "Off" of the phase plan is the unpowered vehicle.

## Requirements

### Nexus-Vehicle-R001

**Statement.** The vehicle shall operate from the on-board battery without an external supply.

- Need: Deliverable 1.1
- Function: Nexus-Logical-101-F01, Nexus-Logical-101-F05
- Derived-from: -
- Allocated-to: Nexus-Physical-05, Nexus-Physical-01, Nexus-Physical-02
- Phase: 1
- Verification: Demo The vehicle powers up from the battery with the harness checks passed

### Nexus-Vehicle-R002

**Statement.** The vehicle shall give the operator a switch for the drive power that leaves the computing power unchanged.

- Need: Deliverable 1.1
- Function: Nexus-Logical-101-F03, Nexus-Logical-501-F02
- Derived-from: -
- Allocated-to: Nexus-Physical-05, Nexus-Physical-06
- Phase: 1
- Verification: Demo With the drive switch off, the drive is unpowered and the computing stays powered

### Nexus-Vehicle-R003

**Statement.** If a current exceeds the rating of the conductor that carries the current, then the vehicle shall interrupt the current.

- Need: Deliverable 1.1
- Function: Nexus-Logical-101-F02
- Derived-from: -
- Allocated-to: Nexus-Physical-05
- Phase: 1
- Verification: Integration Nexus-Physical-05-R007, Nexus-Physical-05-R008, Nexus-Physical-05-R009, Nexus-Physical-05-R010

### Nexus-Vehicle-R004

**Statement.** The vehicle shall accept charge from the supplied charger.

- Need: Deliverable 1.1
- Function: Nexus-Logical-101-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-05 (as-is)
- Phase: 1
- Verification: Demo The pack charges from the supplied charger
- Realised-by: HW

### Nexus-Vehicle-R005

**Statement.** The vehicle shall hold each component in a defined position.

- Need: Deliverable 1.1
- Function: Nexus-Logical-102-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-06
- Phase: 1
- Verification: Integration Nexus-Physical-06-R001

### Nexus-Vehicle-R006

**Statement.** The vehicle shall enclose the wiring and the electronics against contact from outside the vehicle.

- Need: Deliverable 1.1
- Function: Nexus-Logical-102-F02
- Derived-from: -
- Allocated-to: Nexus-Physical-06 (as-is)
- Phase: 1
- Verification: Inspection The harness board is closed under plate 2 and each board sits in a tray
- Realised-by: HW
- Decisions: MEC-16

### Nexus-Vehicle-R007

**Statement.** The vehicle shall present the power switches and the service ports on one face, reachable with the vehicle closed.

- Need: Deliverable 1.1
- Function: Nexus-Logical-102-F03
- Derived-from: -
- Allocated-to: Nexus-Physical-06
- Phase: 1
- Verification: Integration Nexus-Physical-06-R002

### Nexus-Vehicle-R008

**Statement.** The vehicle shall carry a rear-wheel drive, fitted and supplied with power.

- Need: Phase 1: 201 fitted and powered but not driven
- Function: Nexus-Logical-201-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-07, Nexus-Physical-05, Nexus-Physical-01
- Phase: 1
- Verification: Integration Nexus-Physical-05-R002, Nexus-Physical-07-R001, Nexus-Physical-01-R016

### Nexus-Vehicle-R009

**Statement.** The vehicle shall carry an Ackermann front steering, fitted and supplied with power.

- Need: Phase 1: 202 fitted and powered but not driven
- Function: Nexus-Logical-202-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-08, Nexus-Physical-05, Nexus-Physical-01
- Phase: 1
- Verification: Integration Nexus-Physical-05-R003, Nexus-Physical-05-R004, Nexus-Physical-08-R001, Nexus-Physical-01-R017, Nexus-Physical-01-R018

### Nexus-Vehicle-R010

**Statement.** While the vehicle has received no drive command, the vehicle shall keep the rear wheels stationary.

- Need: Phase 1 goal: no motors driven
- Function: Nexus-Logical-201-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-07 (as-is)
- Phase: 1
- Verification: Demo Drive switch on, no command sent: the wheels stay still
- Realised-by: HW

### Nexus-Vehicle-R011

**Statement.** The vehicle shall show continuously on the diagnostic port that the on-board software is alive.

- Need: T2.3
- Function: Nexus-Logical-401-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-04, Nexus-Physical-01, Nexus-Physical-02
- Phase: 1
- Verification: Integration Nexus-Physical-04-R001, Nexus-Physical-04-R002, Nexus-Physical-04-R003, Nexus-Physical-04-R006, Nexus-Physical-04-R007, Nexus-Physical-04-R008, Nexus-Physical-01-R002, Nexus-Physical-01-R003, Nexus-Physical-01-R004, Nexus-Physical-01-R005, Nexus-Physical-02-R002, Nexus-Physical-02-R003, Nexus-Physical-02-R004, Nexus-Physical-02-R005

### Nexus-Vehicle-R012

**Statement.** When an external tool sends new control software to the diagnostic port, the vehicle shall install the new control software with no debug probe attached.

- Need: T1.1
- Function: Nexus-Logical-504-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-04, Nexus-Physical-01
- Phase: 1
- Verification: Integration Nexus-Physical-04-R001, Nexus-Physical-04-R006, Nexus-Physical-01-R006, Nexus-Physical-01-R007, Nexus-Physical-01-R008

### Nexus-Vehicle-R013

**Statement.** The vehicle shall install new control software held on board, with no external tool attached.

- Need: T1.1
- Function: Nexus-Logical-504-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-02, Nexus-Physical-04, Nexus-Physical-01
- Phase: 1
- Verification: Integration Nexus-Physical-04-R006, Nexus-Physical-01-R006, Nexus-Physical-01-R007, Nexus-Physical-01-R008, Nexus-Physical-02-R006, Nexus-Physical-02-R013

### Nexus-Vehicle-R014

**Statement.** If an update is interrupted, then the vehicle shall remain ready to receive a new update.

- Need: T1.1
- Function: Nexus-Logical-504-F03
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 1
- Verification: Integration Nexus-Physical-01-R009

### Nexus-Vehicle-R015

**Statement.** If the new control software is invalid, then the vehicle shall remain ready to receive a new update.

- Need: T1.1
- Function: Nexus-Logical-504-F02, Nexus-Logical-504-F03
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 1
- Verification: Integration Nexus-Physical-01-R008, Nexus-Physical-01-R010

### Nexus-Vehicle-R016

**Statement.** When an external tool sends a new update mechanism to the diagnostic port, the vehicle shall replace the update mechanism.

- Need: T1.2
- Function: Nexus-Logical-504-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-04, Nexus-Physical-01
- Phase: 1
- Verification: Integration Nexus-Physical-04-R006, Nexus-Physical-01-R011, Nexus-Physical-01-R012

### Nexus-Vehicle-R017

**Statement.** The vehicle shall show the state of the software update without tools.

- Need: T1.3
- Function: Nexus-Logical-503-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 1
- Verification: Integration Nexus-Physical-01-R013

### Nexus-Vehicle-R018

**Statement.** When a user requests the software versions, the vehicle shall report the name and the version of each program that the vehicle runs.

- Need: T1.1, T2.1, T2.2
- Function: Nexus-Logical-503-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 1
- Verification: Integration Nexus-Physical-01-R014, Nexus-Physical-02-R009, Nexus-Physical-01-R024, Nexus-Physical-02-R017

### Nexus-Vehicle-R019

**Statement.** When the vehicle powers up, the vehicle shall start the on-board software from on-board storage with no host connection.

- Need: T2.2
- Function: Nexus-Logical-501-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-02
- Phase: 1
- Verification: Integration Nexus-Physical-02-R007, Nexus-Physical-02-R008

### Nexus-Vehicle-R020

**Statement.** The vehicle shall accept a PC on the diagnostic port as a further node of the CAN bus.

- Need: T2.3
- Function: Nexus-Logical-503-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-04
- Phase: 1
- Verification: Integration Nexus-Physical-04-R004, Nexus-Physical-04-R005

### Nexus-Vehicle-R021

**Statement.** The vehicle shall keep the CAN communication free of errors with or without a PC on the diagnostic port.

- Need: T2.3
- Function: Nexus-Logical-401-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-04
- Phase: 1
- Verification: Integration Nexus-Physical-04-R003, Nexus-Physical-04-R007, Nexus-Physical-04-R008

### Nexus-Vehicle-R022

**Statement.** The vehicle shall give external access for debugging the on-board software.

- Need: Phase 1: 503 debug access
- Function: Nexus-Logical-503-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 1
- Verification: Integration Nexus-Physical-01-R015, Nexus-Physical-02-R012

### Nexus-Vehicle-R023

**Statement.** The vehicle shall record the internal communication on board, with a timestamp for each message.

- Need: T2.3
- Function: Nexus-Logical-503-F03
- Derived-from: -
- Allocated-to: Nexus-Physical-02
- Phase: 1
- Verification: Integration Nexus-Physical-02-R010, Nexus-Physical-02-R011

### Nexus-Vehicle-R024

**Statement.** The vehicle shall show continuously on the diagnostic port the signals that the on-board programs exchange.

- Need: T2.3
- Function: Nexus-Logical-401-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-04, Nexus-Physical-01, Nexus-Physical-02
- Phase: 1
- Verification: Integration Nexus-Physical-04-R006, Nexus-Physical-01-R019, Nexus-Physical-01-R020, Nexus-Physical-01-R021, Nexus-Physical-02-R014, Nexus-Physical-02-R015, Nexus-Physical-02-R016
- Decisions: SW-15

### Nexus-Vehicle-R025

**Statement.** While a software update runs, the vehicle shall report the state of the software update on the diagnostic port.

- Need: T1.1
- Function: Nexus-Logical-503-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 1
- Verification: Integration Nexus-Physical-01-R022
- Decisions: SW-16

### Nexus-Vehicle-R026

**Statement.** If a software update fails, then the vehicle shall report the reason of the failure on the diagnostic port.

- Need: T1.1
- Function: Nexus-Logical-503-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 1
- Verification: Integration Nexus-Physical-01-R023
- Decisions: SW-16

### Nexus-Vehicle-R027

**Statement.** If 3 consecutive starts of the control software fail, then the vehicle shall remain ready to receive a new update.

- Need: T1.1
- Function: Nexus-Logical-504-F03
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 1
- Verification: Integration Nexus-Physical-01-R025
- Decisions: SW-24

### Nexus-Vehicle-R028

**Statement.** If 3 consecutive starts of the control software fail, then the vehicle shall report the failed starts on the diagnostic port.

- Need: T1.1
- Function: Nexus-Logical-503-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 1
- Verification: Integration Nexus-Physical-01-R026
- Decisions: SW-24

### Nexus-Vehicle-R029

**Statement.** While the vehicle is in the manual mode, the vehicle shall drive in the requested direction, forward or backward.

- Need: Phase 2 Speed and steering loops
- Function: Nexus-Logical-203-F02, Nexus-Logical-201-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02, Nexus-Physical-07
- Phase: 2
- Verification: Demo The vehicle drives forward and backward on request
- Decisions: SYS-05

### Nexus-Vehicle-R030

**Statement.** While the vehicle is in the manual mode with the pack voltage above 10.5 V, the vehicle shall hold each requested speed from 0.1 m/s to 0.9 m/s on a straight course within 0.05 m/s from 1.5 s after a change of the request in the same direction.

- Need: Phase 2 Speed and steering loops
- Function: Nexus-Logical-203-F03, Nexus-Logical-201-F02, Nexus-Logical-201-F03
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02, Nexus-Physical-07
- Phase: 2
- Verification: Test The speed over a measured distance and in the recording, at 0.1, 0.5 and 0.9 m/s
- Decisions: SYS-05

### Nexus-Vehicle-R031

**Statement.** While the vehicle is in the manual mode, the vehicle shall follow each requested curvature that corresponds to a radius from 0.35 m to 2 m, to the left and to the right, with an error of 15 % of the radius at most.

- Need: Phase 2 Speed and steering loops
- Function: Nexus-Logical-203-F02, Nexus-Logical-202-F01, Nexus-Logical-202-F02
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02, Nexus-Physical-08
- Phase: 2
- Verification: Test The diameter of circles driven to the left and to the right
- Decisions: SYS-05

### Nexus-Vehicle-R032

**Statement.** The vehicle shall limit the driving speed to 1.1 m/s.

- Need: Phase 2 Speed and steering loops
- Function: Nexus-Logical-203-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 2
- Verification: Test A request of 2 m/s gives 1.1 m/s at most
- Decisions: SYS-05

### Nexus-Vehicle-R033

**Statement.** The vehicle shall limit the increase of the driving speed to 1.0 m/s in each second.

- Need: Phase 2 Speed and steering loops
- Function: Nexus-Logical-203-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 2
- Verification: Test A step of the request in the recording
- Decisions: SYS-05

### Nexus-Vehicle-R034

**Statement.** While more than one source requests motion, the vehicle shall follow the request of one source only.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-203-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Test Two sources send different requests
- Decisions: SYS-05

### Nexus-Vehicle-R035

**Statement.** When the on-board software has started, the vehicle shall enter the standby mode.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-501-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 2
- Verification: Demo The mode after each power-up
- Decisions: SYS-05

### Nexus-Vehicle-R036

**Statement.** While the vehicle is in the standby mode, the vehicle shall keep the rear wheels stationary.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-501-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 2
- Verification: Test Motion requests in standby move nothing
- Decisions: SYS-05

### Nexus-Vehicle-R037

**Statement.** While the vehicle is stationary in the standby mode without a fault and without an empty pack, when the operator requests the manual mode together with a speed of zero, the vehicle shall enter the manual mode.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-501-F01, Nexus-Logical-402-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Demo The change of the mode on request, and the refusal with the throttle held, with a fault and with an empty pack
- Decisions: SYS-05

### Nexus-Vehicle-R038

**Statement.** If a fault occurs that prevents safe driving, then the vehicle shall enter the fault mode.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-501-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 2
- Verification: Test Each fault of the fault list, provoked on the stand
- Decisions: SYS-05

### Nexus-Vehicle-R039

**Statement.** The vehicle shall show the mode on the vehicle without tools.

- Need: Phase 2 Operator interface and link
- Function: Nexus-Logical-402-F02
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 2
- Verification: Demo Each mode is recognised at arm's length

### Nexus-Vehicle-R040

**Statement.** If the motion requests of the operator end, then the vehicle shall start a safe stop within 0.5 s.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-501-F03, Nexus-Logical-203-F06
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Test The remote link is cut at the highest speed
- Decisions: SYS-05

### Nexus-Vehicle-R041

**Statement.** If a part of the computing stops, then the vehicle shall start a safe stop within 0.5 s.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-501-F03, Nexus-Logical-203-F06
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02, Nexus-Physical-07
- Phase: 2
- Verification: Test Each node is halted in turn while the wheels turn on the stand
- Decisions: SYS-05, HW-17

### Nexus-Vehicle-R042

**Statement.** When the operator requests an emergency stop, the vehicle shall start a safe stop within 0.2 s.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-501-F02, Nexus-Logical-402-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Test The time from the request to the falling speed in the recording
- Decisions: SYS-05

### Nexus-Vehicle-R043

**Statement.** When a safe stop starts, the vehicle shall reach standstill within 1 s.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-203-F06
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 2
- Verification: Test Safe stops from the highest speed
- Decisions: SYS-05

### Nexus-Vehicle-R044

**Statement.** When a safe stop has ended, the vehicle shall remain stationary until the operator requests the manual mode again.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-501-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 2
- Verification: Test Motion requests after a safe stop move nothing
- Decisions: SYS-05

### Nexus-Vehicle-R045

**Statement.** If the pack voltage stays below 10.5 V for 5 s, then the vehicle shall warn the operator.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-101-F06, Nexus-Logical-402-F02
- Derived-from: -
- Allocated-to: Nexus-Physical-05, Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Test A bench supply in place of the pack
- Decisions: SYS-01

### Nexus-Vehicle-R046

**Statement.** If the pack voltage stays below 9.9 V for 5 s, then the vehicle shall start a safe stop.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-101-F06, Nexus-Logical-501-F05, Nexus-Logical-203-F06
- Derived-from: -
- Allocated-to: Nexus-Physical-05, Nexus-Physical-01
- Phase: 2
- Verification: Test A bench supply in place of the pack
- Decisions: SYS-01, SYS-05

### Nexus-Vehicle-R047

**Statement.** If the pack voltage stays below 9.9 V for 5 s, then the vehicle shall shut down the high-level computing without damage to the stored data.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-101-F06, Nexus-Logical-501-F05
- Derived-from: -
- Allocated-to: Nexus-Physical-05, Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Test A bench supply in place of the pack; the file system is clean at the next start
- Decisions: SYS-01, SW-30

### Nexus-Vehicle-R048

**Statement.** The vehicle shall take motion requests from the remote station over a wireless link.

- Need: Phase 2 Operator interface and link
- Function: Nexus-Logical-403-F01, Nexus-Logical-403-F02, Nexus-Logical-402-F03
- Derived-from: -
- Allocated-to: Nexus-Physical-02
- Phase: 2
- Verification: Demo The vehicle is driven around a room from a laptop
- Decisions: SW-28

### Nexus-Vehicle-R049

**Statement.** If a remote station is unknown to the vehicle, then the vehicle shall refuse the connection.

- Need: Phase 2 Operator interface and link
- Function: Nexus-Logical-403-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-02
- Phase: 2
- Verification: Test A laptop without the credentials
- Decisions: SW-28

### Nexus-Vehicle-R050

**Statement.** The vehicle shall encrypt each message exchanged with the remote station.

- Need: Phase 2 Operator interface and link
- Function: Nexus-Logical-403-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-02
- Phase: 2
- Verification: Test A capture of the wireless link shows no readable message
- Decisions: SW-28

### Nexus-Vehicle-R051

**Statement.** While a remote station is connected, the vehicle shall send the speed, the steering angle, the mode and the pack voltage to the remote station at 5 Hz.

- Need: Phase 2 Operator interface and link
- Function: Nexus-Logical-403-F03, Nexus-Logical-402-F05, Nexus-Logical-203-F07
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Demo The values on the laptop while driving
- Decisions: SW-28

### Nexus-Vehicle-R052

**Statement.** The vehicle shall estimate the position relative to the start point with an error of 10 % of the distance travelled at most.

- Need: Phase 2 Motion state and odometry
- Function: Nexus-Logical-203-F05
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Test A course of known length, driven on a flat floor
- Decisions: SYS-05

### Nexus-Vehicle-R053

**Statement.** When a safe stop or a reset ends a drive, the vehicle shall record the reason of the stop with a timestamp.

- Need: Phase 2 Diagnostics on the bus
- Function: Nexus-Logical-503-F02
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Test The reason of each stop provoked in the tests above
- Decisions: SYS-05

### Nexus-Vehicle-R054

**Statement.** When a fault occurs, the vehicle shall record the fault with a timestamp.

- Need: Phase 2 Diagnostics on the bus
- Function: Nexus-Logical-503-F02
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Test Each fault of the fault list
- Decisions: SYS-05

### Nexus-Vehicle-R055

**Statement.** The vehicle shall record each message that the on-board programs exchange, with a timestamp.

- Need: Phase 2 Diagnostics on the bus
- Function: Nexus-Logical-503-F03
- Derived-from: -
- Allocated-to: Nexus-Physical-02
- Phase: 2
- Verification: Test The recording of a drive, opened on a PC
- Decisions: SW-33

### Nexus-Vehicle-R056

**Statement.** The vehicle shall keep the calibration values while unpowered.

- Need: Phase 2 Actuator and sensor bring-up
- Function: Nexus-Logical-504-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 2
- Verification: Demo A changed value after a power cycle
- Decisions: SW-09

### Nexus-Vehicle-R057

**Statement.** While the vehicle is in the manual mode with a requested curvature of zero, the vehicle shall deviate from a straight line by 0.5 m at most over a distance of 5 m.

- Need: Phase 2 Speed and steering loops
- Function: Nexus-Logical-203-F02, Nexus-Logical-202-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02, Nexus-Physical-08
- Phase: 2
- Verification: Test The deviation after 5 m on a flat floor, forward and backward
- Decisions: SYS-05

### Nexus-Vehicle-R058

**Statement.** When the operator requests the standby mode, the vehicle shall start a safe stop.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-501-F01, Nexus-Logical-203-F06
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Test A request for the standby mode while driving
- Decisions: SYS-05

### Nexus-Vehicle-R059

**Statement.** When the pack is empty, the vehicle shall refuse the manual mode until the next power-up.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-501-F05, Nexus-Logical-501-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 2
- Verification: Test A bench supply in place of the pack, raised again after the stop
- Decisions: SYS-05

### Nexus-Vehicle-R060

**Statement.** While the vehicle is in the manual mode or a rear wheel turns, the vehicle shall refuse a software update.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-504-F01, Nexus-Logical-501-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 2
- Verification: Test An update is started from the diagnostic port while the wheels turn on the stand
- Decisions: SYS-05, SW-09

### Nexus-Vehicle-R061

**Statement.** While a safe stop runs, the vehicle shall ignore each motion request.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-203-F06, Nexus-Logical-501-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 2
- Verification: Test The throttle is held during an emergency stop, and the link returns during a safe stop
- Decisions: SYS-05

### Nexus-Vehicle-R062

**Statement.** The vehicle shall limit the turning rate of the steering to 120 degrees in each second, as the angle of a single wheel in the middle of the front axle.

- Need: Phase 2 Speed and steering loops
- Function: Nexus-Logical-202-F02
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 2
- Verification: Test A step of the requested curvature
- Decisions: SYS-05

### Nexus-Vehicle-R063

**Statement.** The vehicle shall leave the fault mode only when the operator requests the standby mode and each fault is gone.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-501-F01, Nexus-Logical-402-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Test A wheel is held and released, and the mode is observed before and after the request
- Decisions: SYS-05

### Nexus-Vehicle-R064

**Statement.** The vehicle shall take motion requests from a gamepad over a wireless link.

- Need: Phase 2 Gamepad
- Function: Nexus-Logical-402-F03
- Derived-from: -
- Allocated-to: Nexus-Physical-02
- Phase: 2
- Verification: Demo The vehicle is driven around a room with the gamepad, without a laptop
- Decisions: SW-37

### Nexus-Vehicle-R065

**Statement.** If a gamepad is unknown to the vehicle, then the vehicle shall refuse the connection.

- Need: Phase 2 Gamepad
- Function: Nexus-Logical-402-F03
- Derived-from: -
- Allocated-to: Nexus-Physical-02
- Phase: 2
- Verification: Test A second gamepad of the same type, never paired
- Decisions: SW-37

### Nexus-Vehicle-R066

**Statement.** The vehicle shall encrypt each message exchanged with the gamepad.

- Need: Phase 2 Gamepad
- Function: Nexus-Logical-402-F03
- Derived-from: -
- Allocated-to: Nexus-Physical-02
- Phase: 2
- Verification: Test A capture of the wireless link shows no readable message
- Decisions: SW-37

### Nexus-Vehicle-R067

**Statement.** The vehicle shall change between the remote station and the gamepad as the source of the motion requests in the standby mode only.

- Need: Phase 2 Gamepad
- Function: Nexus-Logical-203-F01
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Test The gamepad sends requests while the remote station drives, and the other way round
- Decisions: SW-37, SYS-05
