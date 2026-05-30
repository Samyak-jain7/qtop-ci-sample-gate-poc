.DEFAULT_GOAL := help

.PHONY: help fortifications sample-gate ci

PYTHON ?= python3
SAMPLES_DIR ?= samples
OUTPUT_DIR ?= build/sample-rendered
MAX_FAILURES ?= 0

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

fortifications: ## Run lightweight repository health checks
	@echo "checking generated artifacts"
	@git ls-files | grep -E '(^|/)(build|dist|__pycache__|.pytest_cache)/' \
		&& { echo "generated artifact is tracked"; exit 1; } || true
	@echo "Fortifications OK"

sample-gate: ## Validate bundled samples and write rendered artifacts
	$(PYTHON) tools/validate_samples.py $(SAMPLES_DIR) --output $(OUTPUT_DIR) --max-failures $(MAX_FAILURES)

ci: fortifications sample-gate ## Run the default CI gate
