# Development roadmap

- Establish central repository and four-node protocol: host tested.
- Native Mellivora/OS HTTP participation: VM qualification pending.
- Extend Pico/OS file peer selection and Gizmo/OS client path handling.
- Central device console and deployment UI; explicit paired management
  remains separate from the untrusted room.
- Resident Life workers, graphical TesseraGrid and four-node work units.
- Discovery with explicit consent and verified device identity.
- Experimental routerless coprocessor transport: E04 and E05 physical tests
  passed on Pico 2 W and ESP32; isolated Satchel/OS 7 integration passed
  on PicoCalc. Production key lifecycle and Wi-Fi coexistence remain
  pending. See [qualification](COPROCESSOR-QUALIFICATION.md).
- HB Update: qualify software BOOTSEL, then design staged firmware
  delivery, power-loss recovery and rollback. No automatic OTA yet.
- Standalone developer SDKs, versioned API contracts and additional
  examples; initial SDK builds pass on Mac.
- Continuum: explicit local structured log handoff, then selective
  operational history with privacy controls.

Keep all OSs independently usable. Do not claim hardware support
from model tests. Never commit pairing keys, personal records, private
firmware images, local paths, or live room identifiers.
