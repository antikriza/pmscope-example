.PHONY: dev test build image lint

dev:
	docker build -t pmscope-example:dev .
	docker run --rm -p 8000:8000 pmscope-example:dev

test:
	pip install -e ".[testing]"
	pytest tests/ -v

build:
	docker build -t pmscope-example:dev .

image:
	@if [ -z "$(VERSION)" ]; then echo "Usage: make image VERSION=0.1.0"; exit 1; fi
	docker build -t ghcr.io/antikriza/pmscope-example:$(VERSION) .
	docker push ghcr.io/antikriza/pmscope-example:$(VERSION)
	@echo "Get digest:"
	@docker inspect ghcr.io/antikriza/pmscope-example:$(VERSION) | jq -r '.[0].RepoDigests[0]'

lint:
	pip install ruff && ruff check src/ tests/
