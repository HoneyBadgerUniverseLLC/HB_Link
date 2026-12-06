# HB Link

Local-first communications and development hub for Honey Badger Universe LLC.
A small hobbyist project connecting independent computers, mostly because it
is interesting to see what they can do together.

## Getting started

Python 3.10+ and Tk are needed for the desktop. No cloud account is required.

    make test
    make desktop

The default binds only to loopback. For a private LAN room, explicitly
select the Mac's LAN IPv4 address:

    python3 tools/hb_desktop.py --bind PRIVATE_IPV4 --port 8766

Copy the room URL to your other devices. Closing the desktop discards the
room. Shared applications, messages and file offers are intentionally
ephemeral. The room is plaintext and node names are self-reported;
do not use it for secrets or expose it to the internet.

## Components

| Component | Implementation |
| --- | --- |
| Desktop and Core | tools/hb_desktop.py, hb_relay.py |
| Connect | Explicit room and presence announcements; automatic discovery pending |
| Messenger and Arcade | hb_peer.py, hb_apps.py |
| FileShare | hb_files.py, desktop Files tab |
| Remote | gizmo_diag.py, gizmo_manage.py (paired LAN only) |
| Packages | gizmo_pkg.py, hb_package_run.py |
| Update | hb_update.py (candidate RIA link3 required; no OTA) |
| Cluster | hb_life_cluster.py and native Life workers |
| Continuum | hb_continuum.py, desktop Hub snapshot export |
| SDKs | sdk/ (Gizmo), sdks/pico/, sdks/mellivora/ |
| Native builds | tools/hb_build.py — [build adapter](docs/BUILD.md) |

## Native systems

- [Mellivora/OS](https://github.com/James-HoneyBadger/Mellivora_OS)
- [Pico/OS](https://github.com/James-HoneyBadger/Pico_OS)
- [Gizmo/OS](https://github.com/James-HoneyBadger/Gizmo_OS)
- [HB Continuum](https://github.com/James-HoneyBadger/HB_Continuum)

Native clients remain in their own OS source trees. The hub holds shared
protocols and application build tools, not firmware or private pairing keys.

    make gizmo-sdk
    make pico-sdk
    make mellivora-sdk

The SDKs require LLVM-MOS, ARM GNU Toolchain and NASM respectively.
See their READMEs. These starter kits do not replace the full OS source trees.

## Qualification

Mac GUI and four-node host relay tests passed. Earlier three-node
hardware qualification used Mac, PicoCalc and Gizmo; one distributed
Life generation matched the reference. Mellivora/OS native network
participation and four-node distributed computation are not yet qualified.
Gizmo link3 software BOOTSEL is a development candidate, not installed.
Continuum integration was tested with four synthetic records in a
temporary archive, including duplicate detection. No personal archive
was accessed.

See the [ecosystem integration plan](docs/ECOSYSTEM.md), [native build guide](docs/BUILD.md), [protocol](docs/PROTOCOL.md), [Continuum integration](docs/CONTINUUM.md)
and [roadmap](docs/ROADMAP.md).

GPLv3; existing source licenses and notices are preserved. See LICENSE
and the SDK-specific license files.

Part of the [Honey Badger Universe workshop](https://github.com/James-HoneyBadger/James-HoneyBadger#philosophy--open-source-commitment). Built for curiosity; shared for anyone interested.
