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
| E07: experimental encrypted store and recovery | Two Pico 2 W and one classic ESP32 | 10/10 transaction-boundary reset cases; 3/3 physical cold-power recoveries; 6/6 post-recovery directed service exchanges; 3/3 independent post-recovery store checks |
| E08: hardware security diagnostics and simulated incomplete writes | Two Pico 2 W and one classic ESP32 | 16/16 physical-board reset/incomplete-record recoveries; 19/19 independent envelope checks; 6/6 post-recovery directed exchanges |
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

## E07 encrypted storage and recovery

E07 uses AES-256-GCM authenticated envelopes for pairwise root keys
with a fresh random nonce, board identity and generation bound as
associated data, and an operator-supplied high-entropy wrapping key
held in volatile memory. The Pico candidate uses two alternated
reserved flash sectors with separate commit markers; the ESP32 uses
two NVS blobs. On cold boot the stores start locked. An incorrect
unlock key is rejected.

On the physical lab hardware, all ten deliberate transaction-boundary
resets passed: four on each Pico (before erase, after erase, after
envelope, after marker), and two on the ESP32 (before and after NVS
commit). All seven pre-commit cases recovered the preceding record;
all three post-commit cases recovered the new record. Independent
Apple CryptoKit verification authenticated the recovered envelopes
and rejected wrong keys and modified tags.

All three boards were then observed to disconnect and return on USB.
Each started locked, rejected an incorrect wrapping key and recovered
the existing records using the correct key. Six directed encrypted
service exchanges and three independent post-cycle CryptoKit checks
passed. An initial incomplete manual attempt and the USB-location
guard adjustment are retained in private evidence. The lab enrollments
were revoked and the stores locked. Original backups and E05, E06 and
E07 candidate checksums matched; no Vega or PicoCalc firmware was
accessed and no original or golden release changed.

E07 qualifies encrypted-at-rest software storage and controlled reset
boundaries, not hardware-backed key custody or electrical brownout
during an erase/program pulse. It does not prevent physical rollback,
debug access, or arbitrary firmware replacement. No OTP/eFuses were
written, and no production security claim or firmware release is made.

## E08 hardware diagnostics and simulated incomplete writes

The isolated E08 candidate added read-only hardware security diagnostics
and explicitly rejects requests for an unavailable hardware vault.
Both RP2350 boards reported brownout detection enabled; the classic
ESP32 reported flash encryption and secure boot disabled. No OTP or
eFuses were programmed and hardware key custody is not qualified.

On the physical boards, all sixteen controlled reset/incomplete-record
cases passed (six per Pico and four on the ESP32). Thirteen pre-commit
cases recovered the preceding authoritative record; three post-commit
cases recovered the new record. The added Pico cases intentionally
programmed a partial envelope or commit marker before resetting. The
ESP32 cases staged truncated or complete pending NVS records without
publishing the authoritative slot. These are deliberate incomplete
logical writes, not measured electrical brownouts or interruptions
during a flash erase/program pulse.

Nineteen independent CryptoKit authenticated-envelope checks passed
(three initial and sixteen recovered). All six directed service paths
passed after recovery; all lab enrollments were revoked and stores
locked. The host storage model also passed its interruption and
corruption cases under address and undefined-behavior sanitizers.

The Pico E06/E07 reserved sectors were compared before/after flashing
and remained byte-for-byte unchanged. Only the ESP32 application
partition was flashed after identity and partition-table verification.
Original backups and E05–E08 candidate hashes matched. No Vega,
PicoCalc or golden release was modified. No released feature or
production security certification is implied.

## E09 practical secure-element and recovery model

E09 is a software-first, isolated continuation. The host journal model
uses an authenticated provider interface identified by a key handle
rather than passing a wrapping key into the journal layer. E09 uses
distinct journal identifiers and associated data; no previous firmware
or storage layout was changed. The host-only test provider implements
AES-GCM using disposable software keys. The actual secure-element
connection remains unavailable and no production software fallback is
provided.

On January 1, 2027, the host model passed 500/500 simulated interruption
cases (100 repetitions at each of five stages): 400 pre-commit cases
recovered the preceding generation, and 100 post-commit cases recovered
the new generation despite loss of acknowledgement. Wrong key and
device binding, corrupted or unreadable committed records, skipped
generation rejection before writing, and absent, unauthenticated or
disconnected provider rejection/reconnect recovery also passed.
Provider-contract tests verified rejection and clearing of output on
denied operations. Normal compilation and an undefined-behavior
sanitizer run passed. AddressSanitizer stalled before main during macOS
allocator initialization; no AddressSanitizer pass is claimed.

These are host-model results, not physical power-loss or hardware
cryptography tests. No E09 device firmware was built or flashed, and
no E08 physical observations are counted as E09 passes. The three
original firmware backup checksums, E05–E08 candidate checksums and
original E09 scaffold checksums matched after testing. No Vega,
PicoCalc, original firmware or golden release was modified.

The practical next step is a dedicated Pico 2 W breakout-board
experiment with an optional SE051C2 secure element over I2C. Driver,
middleware licensing, authenticated session, nonexportable key policy
and nonce handling must be verified before hardware custody can be
claimed. Peer root and session secrets may still enter MCU RAM.
No irreversible OTP/eFuse changes are planned.

Physical recovery testing, when hardware is available, will use
ordinary USB power removal/reconnection, disposable records, operation
markers and post-boot authentication and encrypted service checks.
Missed operation windows are inconclusive. Instrumented electrical
brownout qualification is deferred; power removal is not equivalent
to a measured brownout. No production security or release claim is made.

## Remaining work

- Hardware-backed key custody, production provisioning, practical physical
  power-loss recovery, anti-rollback and independent review; do not reuse
  an AES-GCM key/nonce across resets or sessions. Instrumented electrical
  brownout recovery within flash operations is deferred.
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
