# Experimental ESP-NOW coprocessor qualification

**2027-01-01 — physical hardware, not a released feature.**

The HB Coprocessor Lab investigated a routerless, native ESP-NOW transport
for HB Link. It is independent of the existing HTTP room protocol and is
not yet part of the published firmware or production paired management.

## Results

| Experiment | Hardware | Recorded result |
| --- | --- | --- |
| E04: authenticated transport | Two Pico 2 W (RP2350/CYW43) and one classic ESP32 | 126/126 authenticated deliveries; six directed links; 18/18 invalid frames rejected; 6/6 lost-ACK recoveries and duplicate suppressions |
| E05: authenticated encryption and services | Same three boards | 144/144 encrypted deliveries; six directed links; 18/18 native service replies; 18/18 independently verified request decryptions with Apple CryptoKit; 24/24 invalid frames rejected; 6/6 lost-ACK recoveries and duplicate suppressions |
| E06: experimental key lifecycle and Wi-Fi coexistence | Two Pico 2 W and one classic ESP32 | 12/12 encrypted service requests and replies offline; 3/3 reboot persistence; 6/6 peer reconnections; rotation and revocation on one Pico/ESP32 pair; 60/60 service requests and replies during Wi-Fi traffic; 400/400 UDP round trips |
| E05: isolated Satchel/OS 7 integration | Physical PicoCalc (Pico 2 W) and all three lab peers | 81/81 encrypted deliveries; six directed links; 21/21 native service replies; 12/12 invalid frames rejected; 3/3 lost-ACK recoveries and duplicate suppressions |

All transport processing and service handling occurred on the physical
microcontrollers; the host coordinated tests. The tested read-only native
services were binary echo, device identity and capability discovery.

E04 used HMAC-SHA256 authentication. E05 used AES-256-GCM authenticated
encryption with pairwise, freshly provisioned temporary keys and session
identifiers; authenticated delivery acknowledgments, retries, duplicate
suppression and replay rejection; and at most 128 application payload
bytes per frame. MAC addresses, frame type, length and other header
metadata are not confidential. No cloud service or access point was
required during these tests.

Invalid-frame cases included tampering, incorrect session identifiers and
replay. E05 additionally tested ciphertext and tag tampering separately.
The independent CryptoKit check was performed on standalone E05 service
requests, not on every packet or on the Satchel integration.

## Satchel/OS integration

A private, isolated Satchel/OS 7 candidate added an opt-in experimental
serial service console, using the existing CYW43 networking owner. Both
enabled and default-disabled firmware builds passed; the existing host
regression suite completed 14,547 checks with zero failures. Relative to
the default-disabled build, the enabled build added 8,680 bytes of text
and 3,604 bytes of static RAM (BSS).

The SD card was removed during the physical test. After all three peer
tests, the previously corrected Satchel firmware was restored and the
entire 4 MiB flash was verified byte-for-byte against its pre-test backup.
A subsequent boot into RASH verified the expected firmware. The original
SD cards, other firmware backups, Vega and existing golden releases were
not modified.

The device name, program binaries, raw test logs, private paths and
pairing credentials are deliberately omitted from this public record.
Original qualification evidence and checksums are retained privately.

## E06 key lifecycle and coexistence

The three standalone lab endpoints used persistent pairwise root keys,
monotonic key epochs, authenticated nonce exchange and separately derived
AES-GCM session keys. Enrollment persisted across reboot; fresh sessions
were established after reboot on all three boards. Rotation, mismatched
epoch rejection, equal-epoch rejection, persistent revocation and
higher-epoch reenrollment passed on one Pico/ESP32 pair.

An isolated WPA2 access point on the spare ESP32 used channel 6. Both
Pico 2 W boards associated and exchanged 200/200 UDP echo probes each
while all six directed ESP-NOW links completed 60/60 encrypted native
service requests and matching replies. An initial AP status parsing
timeout was traced to a literal newline escape in the diagnostic; the
corrected host parser passed on the same firmware. The test AP was stopped
and all six lab enrollments were revoked. Original firmware backups and
E05 candidate hashes matched before and after testing. No PicoCalc or
Vega firmware was modified.

This is a scoped lab result, not production security certification.
Persistent root keys were stored without hardware-backed encryption;
previous records can remain in flash. The experimental PSK exchange has
no forward secrecy and has not undergone independent cryptographic review.
No arbitrary Wi-Fi network, roaming or power-loss recovery claim is made.

## Remaining work

- Protected key storage, production provisioning, power-loss recovery and
  independent review; do not reuse an AES-GCM key/nonce across resets or sessions.
- Broader Wi-Fi coexistence, reassociation, endurance and resource
  qualification; the current Satchel experiment operates offline.
- Dedicated public transport API, license and dependency review before
  distributing any experimental firmware or source.
- Separate qualification of actual Gizmo, Rogue and Vega OS integration.
  Borrowed development boards were tested as independent endpoints,
  not while running those operating systems.

The experimental backend is not a security certification, firmware
update path, remote shell, or replacement for the existing room protocol.
No firmware is made available by this documentation update.
