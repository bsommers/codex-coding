PYTHON ?= python3
export PYTHONPATH := $(CURDIR)/src
TARGETS = doctor validate-docs validate-instructions validate-plan lint typecheck test-unit test-integration test-contract test-security test-e2e benchmark verify verify-harness report
.PHONY: $(TARGETS)
$(TARGETS):
	$(PYTHON) -m codex_harness.cli $@
