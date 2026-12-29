# Glossary

The terms the requirements use, defined once (GtWR R4, R36). Systems engineering terms (system-of-interest, system
element, enabling system, allocation) are defined in [`../system/method.md`](../system/method.md) and not repeated here.
A term in a requirement means exactly what this file says.

## Vehicle level: the black-box terms

| Term | Meaning |
|---|---|
| **Component** | Any part fitted to the vehicle |
| **Computing**, **computing power** | Whatever in the vehicle runs software, and the supply that powers it. At element level: the RT-Node and the Linux-Node on the logic branch |
| **Control software** | The software of the vehicle's real-time control. At element level: the application on the RT-Node |
| **Debug probe** | A tool that programs or halts a processor through its debug interface, such as an ST-LINK |
| **Diagnostic port** | The vehicle's external CAN connection, a male DE-9 on the rear fascia (HW-18) |
| **Drive**, **drive power** | What moves the vehicle (the rear-wheel drive and the steering), and the supply that powers it. At element level: the drive branch |
| **Drive command** | A request to move the rear wheels or the steering. Phase 1 sends none; from Phase 2 it is a motion request |
| **External tool** | Software on a PC connected to the diagnostic port, part of the enabling system |
| **Internal communication** | The messages exchanged between parts of the vehicle. At element level: the traffic on the CAN bus |
| **Fault** | A condition that prevents safe driving. At element level: the faults the RT-Node detects, Nexus-Physical-01-R038 to R040. A low or an empty pack is not one of them |
| **Low pack**, **empty pack** | The pack voltage has stayed below 10.5 V, or below 9.9 V, for 5 s |
| **Mode** | One of standby, manual and fault. The wheels move in the manual mode only. The vehicle leaves the fault mode on a request of the operator only. The RT-Node owns the mode (SYS-05) |
| **Motion request** | A request for a speed and a curvature of the vehicle. The sign of the speed gives the direction. The curvature is one over the turning radius: zero is straight ahead, positive is to the left. A speed of zero is a motion request too |
| **On-board software** | All software the vehicle runs |
| **On-board storage** | Storage inside the vehicle that holds software: the flash of the RT-Node and the SD card of the Linux-Node |
| **Gamepad** | A hand-held controller with sticks and buttons, paired with the vehicle, from which the operator can drive without the remote station (SW-37) |
| **Operator** | The person who uses the vehicle at its rear fascia; later also through the remote station or a gamepad |
| **Power switches** | SW1 (DRIVE) and SW2 (LOGIC) on the rear fascia (HW-08, MEC-06) |
| **Program** | One piece of on-board software that runs on its own: the bootloader, the FBL-Updater, the application, each program on the Linux-Node |
| **Remote station** | The laptop from which the operator drives the vehicle over the wireless link |
| **Safe stop** | Bringing the vehicle to rest by software, with a speed that falls evenly to zero. Nothing that is requested interrupts a safe stop. The vehicle is then in the standby mode, or in the fault mode |
| **Service ports** | The ports for maintenance and debugging: the diagnostic port, the ST-LINK USB port, the FRDM console port |
| **Software is alive** | The on-board software publishes its heartbeats on the diagnostic port |
| **Software update**, **update** | Replacing the control software through the update mechanism |
| **State of the software update** | One of: update idle, update receiving, update mechanism being replaced, application running |
| **Update mechanism** | The software that installs control software. At element level: the bootloader of the RT-Node |

## Element level

| Term | Meaning |
|---|---|
| **Accept a software-update request** | In Phase 1 the RT-Node accepts each request. From Phase 2 it refuses one while the vehicle is in the manual mode or a rear wheel turns (Nexus-Physical-01-R057) |
| **Active source** | The source whose motion requests the motion manager passes on |
| **Application region** | The part of the STM32 flash that holds the application, fixed by the memory map of the RT-Node |
| **Bootloader**, **FBL** | The flash bootloader of the RT-Node, software element `Nexus-Physical-01-04` |
| **Bootloader region** | The part of the STM32 flash that holds the bootloader, fixed by the same memory map |
| **Broker** | The Mosquitto MQTT broker of the Linux image, through which the applications exchange messages (SW-27) |
| **CAN matrix** | The definition of the bus: bit rate, node IDs, Cyphal subjects and services, and rates. Released by tag in `Nexus-Common` (SW-14) |
| **Configuration table** | The table in `Nexus-Enabling.md` that names the repository and build target implementing each software element |
| **Drive branch** | The circuit SW1 switches: the motor driver and the steering UBEC (HW-08, HW-14) |
| **Failed start** | A start of the image in the application region that ends in a reset before the image has cleared the start record (SW-24). A power loss ends the count |
| **FBL-Updater** | Software element `Nexus-Physical-01-05`: an image whose only job is to rewrite the bootloader region. Built from the same repository as the bootloader |
| **Fault state** | The message in which the RT-Node reports the present and the stored faults, minor faults included (SW-35) |
| **Heartbeat** | The periodic Cyphal message by which a node announces that it runs (SW-01) |
| **Heartbeat program** | The name of the vehicle gateway in Phase 1, in the phase plan and the decisions |
| **Image** | A program in the binary form that is written to flash or to the SD card |
| **Independent watchdog** | The timer of the STM32H533, with a clock of its own, that resets the chip when the software stops refreshing it (SW-24) |
| **Linux-Flasher** | The flashing client when it runs on the FRDM-IMX91S. It is a node of its own beside the Linux-Node, because it is a second program with its own heartbeat (SW-15) |
| **Linux-Node** | The node for high-level compute, `Nexus-Physical-02`: the FRDM-IMX91S with its SD card and software. It drives the RT-Node. "FRDM node" in the decisions before SW-15 |
| **Logic branch** | The circuit SW2 switches: the 5 V converter, which feeds both nodes (HW-08, HW-17) |
| **Memory map** | The division of the STM32 flash into the bootloader region and the application region, a design artefact of the RT-Node, fixed by SW-09 |
| **Minor fault** | A condition that the RT-Node reports in the fault state and that leaves the mode as it is, since the vehicle can still drive safely. It is not a fault (SW-35) |
| **Motion state** | The message in which the RT-Node reports the measured speed, the commanded steering angle, the mode, the pack voltage, the low and the empty pack, and the reason of the last safe stop (SW-35) |
| **Node** | The general term for whatever takes part in the CAN bus with its own node ID. NEXUS has four: the **RT-Node**, the **Linux-Node**, the **Linux-Flasher** and the **Tester**. In the file of a node, "the node" is that node. The node IDs are in the CAN matrix |
| **Node info** | The Cyphal service through which a node reports its name and version (SW-01) |
| **Operator source** | A program that brings the requests of the operator to the broker: the remote gateway or the gamepad gateway (SW-37) |
| **Pack voltage** | The voltage of the 3S battery, 11.1 V nominal |
| **Present fault**, **stored fault** | A fault or a minor fault that is there now; one that has been there since the stored faults were last cleared. A present fault is a stored fault too |
| **RT-Node** | The node for real-time control, `Nexus-Physical-01`: the NUCLEO-H533RE on its carrier boards with its software. "STM32 node" in the decisions before SW-15 |
| **Software element** | A system element made of software, handed over to the team that implements it |
| **Start record** | The record in the backup SRAM that counts the starts of the image in the application region since the last confirmed one. The image confirms its start by clearing it (SW-24) |
| **Status code** | The free 8-bit code in the Cyphal heartbeat. The bootloader reports the state of an update and the reason of a failure in it, with the codes of the CAN matrix (SW-16) |
| **Test message** | A message of the CAN matrix whose name starts with `test_`, for the bus test between the RT-Node and the Linux-Node (SW-15) |
| **Test request** | A test message that the Linux-Node sends: the readiness command, the speed or the steering angle. The RT-Node answers the readiness command with its **test state**, the other two with an echo |
| **Tester** | The node that is not in the vehicle: the PC on the diagnostic port, with the flashing client or a diagnostic tool. Part of the enabling system |
| **Time of origin** | The time on the monotonic clock of the Linux-Node from which the age of a request counts. For a request of the remote station it is the time stamp of the node that the remote station returns, so the clocks of the two are never compared |
| **Version record** | The 64 bytes at a fixed offset of each STM32 image that hold its version string (SW-08, SW-11) |
| **Version registers** | The two Cyphal registers that report the version records of the bootloader and the application (SW-13) |
