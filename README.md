# HB Link

<!-- hbu-portfolio-badges -->
[![Checks](https://github.com/HoneyBadgerUniverseLLC/HB_Link/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/HoneyBadgerUniverseLLC/HB_Link/actions/workflows/checks.yml) [![Release](https://img.shields.io/github/v/release/HoneyBadgerUniverseLLC/HB_Link?include_prereleases)](https://github.com/HoneyBadgerUniverseLLC/HB_Link/releases) [![License](https://img.shields.io/github/license/HoneyBadgerUniverseLLC/HB_Link)](https://github.com/HoneyBadgerUniverseLLC/HB_Link/blob/main/LICENSE)
<!-- /hbu-portfolio-badges -->

[Project Wiki](https://github.com/HoneyBadgerUniverseLLC/HB_Link/wiki)

A local communications and development hub for Honey Badger Universe systems. Connect independent computers, exchange messages and work with hardware over local connections.

```sh
make desktop
```

Requires Python 3.10+ and Tk. Network listeners default to loopback.

[Build guide](docs/BUILD.md) | [Protocol](docs/PROTOCOL.md) | [Roadmap](docs/ROADMAP.md)

[Experimental coprocessor qualification](docs/COPROCESSOR-QUALIFICATION.md): authenticated and encrypted ESP-NOW communication tested on Pico 2 W, ESP32 and an isolated Satchel/OS 7 build. Not yet a released feature.

GPLv3; existing source and SDK-specific licenses remain in effect. See the [Mellivora SDK](sdks/mellivora/LICENSE), [Pico SDK](sdks/pico/LICENSE) and its [legacy MIT terms](sdks/pico/LICENSE-MIT-LEGACY).

Maintained by Honey Badger Universe LLC. Existing copyright, license grants and third-party notices remain in effect.
