# Nexus-Physical-02-09 - Odometry

Software element, level 2, handed over: the repository in the [configuration table](../../system/Nexus-Enabling.md) derives its own software requirements from these and cites their IDs. Written to [../system/method.md](../../../system/method.md) and [rules.md](../../rules.md).

- **Purpose and boundary.** The Linux program that integrates the speed and the steering angle reported by the RT-Node into a position and a heading (SW-26).
- **Interfaces.** The broker, over MQTT with Protobuf messages (SW-27, SW-29).
- **Allocated functions.** 203 F5.
- **Modes.** Running.

## Requirements

None of its own yet: the requirements of the node are allocated to it as they are. Its own are written before its work starts.
