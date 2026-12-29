# Nexus-Physical-02-11 - Remote gateway

Software element, level 2, handed over: the repository in the [configuration table](../../system/Nexus-Enabling.md) derives its own software requirements from these and cites their IDs. Written to [../system/method.md](../../../system/method.md) and [rules.md](../../rules.md).

- **Purpose and boundary.** The Linux program that carries the chosen messages between the vehicle and the remote station (SW-26, SW-28).
- **Interfaces.** The broker, over MQTT with Protobuf messages (SW-27, SW-29); the remote station, over Zenoh with TLS on Wi-Fi.
- **Allocated functions.** 402 F2 to F5, 403 F1 to F3, 501 F1 to F3.
- **Modes.** Running.

## Requirements

None of its own yet: the requirements of the node are allocated to it as they are. Its own are written before its work starts.
