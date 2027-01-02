# HB Link room protocol
HTTP/1.0, explicit private LAN IPv4 and port, ephemeral 16 lowercase hex
room identifier. Prefix every route with /h/ROOM. Responses are ASCII text
with a trailing newline, except sealed raw file downloads. No TLS or
verified per-node identity. This is not the paired management protocol.
The separately tested [experimental ESP-NOW coprocessor transport](COPROCESSOR-QUALIFICATION.md)
is not this HTTP room protocol and does not change its security properties.

Node labels: mac, pico, gizmo, mellivora.
- GET /NODE: latest message, non-destructive.
- GET /FROM/TO/TEXT: percent-encoded 1–48 printable ASCII characters.
- GET /p/NODE/hello: presence announcement; /p/list reports seen within
  60 seconds or unknown. Presence is not proof of identity.
- GET /a/help: shared applications. Tic-tac-toe, tally, notes and Life
  accept all four nodes; Nim intentionally preserves the original three
  player rotation. Mutations use revision checks.
- GET /f/begin/FROM/TO/NAME/SIZE: create bounded offer (1–4096 bytes).
  put/FROM/TO/ID/OFFSET/HEX uploads up to 24 bytes sequentially.
  seal/FROM/TO/ID returns SHA-256. status/FROM/TO reports offer.
  get/FROM/TO/ID/OFFSET returns hex, raw/FROM/TO/ID returns exact bytes,
  discard/FROM/TO/ID removes the offer explicitly. Existing slots are
  never silently overwritten.
- GET /l/pico/work and /l/pico/done/TOKEN/HEX: single bounded Life work
  unit. A separate coordinator verifies returned stripes; no shell commands.

Mellivora/OS already has a native HTTP client. Example from its shell
(after DHCP), using the actual Mac address, port and room:

    curl MAC_IPV4:PORT /h/ROOM/p/mellivora/hello
    curl MAC_IPV4:PORT /h/ROOM/mellivora/mac/hello
    curl MAC_IPV4:PORT /h/ROOM/mellivora

These examples are pending VM qualification. Pico/OS uses fetch or hblink
and Gizmo/OS uses HBLINK.BIN. Current native file commands on Pico/OS
recognize only mac and gizmo. Paths must fit the native client buffer.
No peer can use room routes to access the Mac filesystem, Continuum,
paired management keys, or firmware update commands.
