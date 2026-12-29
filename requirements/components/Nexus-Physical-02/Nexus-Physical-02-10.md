# Nexus-Physical-02-10 - Supervisor

Software element, level 2, handed over: the repository in the [configuration table](../../system/Nexus-Enabling.md) derives its own software requirements from these and cites their IDs. Written to [../system/method.md](../../../system/method.md) and [rules.md](../../rules.md).

- **Purpose and boundary.** The Linux program that watches the health of the applications and powers the operating system off on an empty pack (SW-26, SW-30).
- **Interfaces.** The broker, over MQTT with Protobuf messages (SW-27, SW-29); systemd-logind, over D-Bus.
- **Allocated functions.** 501 F5.
- **Modes.** Running.

## Requirements

None of its own yet: the requirements of the node are allocated to it as they are. Its own are written before its work starts.
