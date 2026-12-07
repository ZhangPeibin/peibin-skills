.PHONY: check audit lint

UV ?= uv
UV_RUN := $(UV) run --isolated --no-project --no-config --no-env-file

check:
	$(UV_RUN) --with PyYAML==6.0.2 -- python3 -I scripts/check.py

audit:
	python3 -I scripts/audit_agent_text.py --strict

lint:
	$(UV_RUN) --with ruff -- ruff check scripts
