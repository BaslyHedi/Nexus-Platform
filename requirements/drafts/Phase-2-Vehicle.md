# Phase 2, vehicle requirements: DRAFT

**Agreed in content, not in force.** These are proposed for [Nexus-Vehicle](../system/Nexus-Vehicle.md), in its format and with the numbers they would take there. They
move into that file together with the requirements of the nodes derived from them, since the checker accepts no allocation without a child. This
file is then deleted.

- They come from the Phase 2 goal in [phases.md](../../system/phases.md) and from [SYS-05](../../decisions/SYS-System-Decisions.md).
- Hedi agreed the values and the restart after a safe stop (R044). They were then checked against the geometry and the motor data of the chassis, in the [chassis](../../bom/parts/2.1-Hiwonder-Ackermann-Chassis/SPECS.md) and [motor](../../bom/parts/2.3-Servo-LD-1501MG/SPECS.md) notes.

## Open points

| # | Point | Touches |
|---|---|---|
| 1 | **The motors as delivered do not reach the speeds.** 1 m/s takes 255 rpm at the 75 mm wheels. Hiwonder lists the kit with the 1:90 motor: 0.43 m/s with no load, 0.33 m/s at rated load. The 1:30 motor of the same series gives 1.26 and 1.10 m/s. Hedi decides: change the motors, or lower R030 to 0.3 m/s and R032 to what the motors give | R030, R032 |
| 2 | **A halted RT-Node may not stop the wheels in 0.5 s.** Its watchdog resets it after 2 s (SW-24), and whether the motor module stops by itself is not measured ([HW-17](../../decisions/HW-Electrical-Decisions.md)) | R041 |
| 3 | At 1 m/s the vehicle travels 0.5 m in the 0.5 s before the safe stop starts, and up to 0.5 m more while it brakes evenly for 1 s | R040, R043 |
| 4 | After the shutdown on a low pack the pack still feeds both nodes, because there is no cut-off (SYS-01). The operator has to switch off | R047 |
| 5 | The tightest radius is about 0.24 m by calculation, from the 171.5 mm wheelbase and the 36 degree limit in Hiwonder's code. It is not measured. The range of R031 stops at 2 m because beyond it 15 % of the radius is less than about 0.6 degrees of wheel angle | R031 |
| 6 | The fault list does not exist yet | R038, R054 |

## Driving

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

**Statement.** While the vehicle is in the manual mode, the vehicle shall hold each requested speed from 0.1 m/s to 0.7 m/s within 0.1 m/s from 1 s after a change of the request.

- Need: Phase 2 Speed and steering loops
- Function: Nexus-Logical-203-F03, Nexus-Logical-201-F02, Nexus-Logical-201-F03
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02, Nexus-Physical-07
- Phase: 2
- Verification: Test The speed over a measured distance and in the recording, at 0.1, 0.4 and 0.7 m/s
- Decisions: SYS-05

### Nexus-Vehicle-R031

**Statement.** While the vehicle is in the manual mode, the vehicle shall drive each requested turning radius from 0.3 m to 2 m with an error of 15 % at most.

- Need: Phase 2 Speed and steering loops
- Function: Nexus-Logical-203-F02, Nexus-Logical-202-F01, Nexus-Logical-202-F02
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02, Nexus-Physical-08
- Phase: 2
- Verification: Test The diameter of circles driven to the left and to the right
- Decisions: SYS-05

### Nexus-Vehicle-R032

**Statement.** The vehicle shall limit the driving speed to 1.0 m/s.

- Need: Phase 2 Speed and steering loops
- Function: Nexus-Logical-203-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01
- Phase: 2
- Verification: Test A request of 2 m/s gives 1.0 m/s at most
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

## Modes

The modes are standby, manual and fault. "Off" of the phase plan is the unpowered vehicle.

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
- Allocated-to: Nexus-Physical-01, Nexus-Physical-07
- Phase: 2
- Verification: Test Motion requests in standby move nothing
- Decisions: SYS-05

### Nexus-Vehicle-R037

**Statement.** While no fault is present, when the operator requests the manual mode, the vehicle shall enter the manual mode.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-501-F01, Nexus-Logical-402-F04
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Demo The change of the mode on request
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

## Stopping

A **safe stop** brings the vehicle to rest by software. SW1 stays the way that needs no software (R002).

### Nexus-Vehicle-R040

**Statement.** If the motion requests of the operator end, then the vehicle shall start a safe stop within 0.5 s.

- Need: Phase 2 Vehicle modes and safe stop
- Function: Nexus-Logical-501-F03, Nexus-Logical-203-F06
- Derived-from: -
- Allocated-to: Nexus-Physical-01, Nexus-Physical-02
- Phase: 2
- Verification: Test The remote link is cut at 0.5 m/s and at the highest speed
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
- Allocated-to: Nexus-Physical-01, Nexus-Physical-07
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

## Battery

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

## Remote station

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

## Motion state, records and parameters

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

**Statement.** When a safe stop starts, the vehicle shall record the reason of the safe stop with a timestamp.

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
