PYTHON ?= python3
.PHONY: test desktop gizmo-sdk pico-sdk mellivora-sdk
test:
	@set -e; for t in tests/*_test.py; do $(PYTHON) "$$t"; done
desktop:
	$(PYTHON) tools/hb_desktop.py --bind 127.0.0.1
gizmo-sdk:
	sh sdk/build-example.sh
pico-sdk:
	$(MAKE) -C sdks/pico/tools/sdk
mellivora-sdk:
	$(MAKE) -C sdks/mellivora
