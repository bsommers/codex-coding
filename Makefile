PYTHON ?= python3
export PYTHONPATH := $(CURDIR)/src
TARGETS = doctor validate-docs validate-instructions validate-plan lint typecheck test-unit test-integration test-contract test-security test-e2e benchmark verify verify-harness report
.PHONY: $(TARGETS)
ifneq ($(wildcard .venv/bin/python3),)
$(TARGETS): export PATH := $(CURDIR)/.venv/bin:$(PATH)
endif
$(TARGETS):
	$(PYTHON) -m codex_harness.cli $@

# Build as the current user. Only the shared environment needs elevation.
PREFIX ?= /usr/local
SUDO ?= sudo
.PHONY: install-system install-uv
install-system:
	@set -eu; out=$$(mktemp -d); trap 'rm -rf "$$out"' EXIT; \
	$(PYTHON) -m pip wheel --no-deps --wheel-dir "$$out" .; \
	$(SUDO) ./scripts/install-system.sh "$$out"/codex_harness-*.whl "$(PREFIX)"

install-uv:
	uv tool install .
