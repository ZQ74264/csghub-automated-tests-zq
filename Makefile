.PHONY: install test-api test-ui test-all clean

install:
	pip install -r requirements.txt
	playwright install

test-api:
	cd api-tests && pytest tests/ -v

test-ui:
	cd ui-tests && pytest tests/ -v

test-ui-headed:
	cd ui-tests && pytest tests/ -v --headed

test-all: test-api test-ui

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type d -name .pytest_cache -exec rm -rf {} +
	rm -rf test-results
	rm -rf playwright-report
