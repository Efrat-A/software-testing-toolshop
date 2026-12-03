.PHONY: install test sanity progression ui api firefox guest signed-in allure clean

install:
	uv sync
	uv run playwright install chromium firefox

test:
	uv run pytest -n 4

sanity:
	uv run pytest -m sanity -n 4

progression:
	uv run pytest -m progression -n 4

ui:
	uv run pytest -m ui -n 4

api:
	uv run pytest -m api

firefox:
	uv run pytest -m ui -n 4 --browser firefox

guest:
	uv run pytest -m guest -n 4

signed-in:
	uv run pytest -m signed_in -n 4

allure:
	uv run pytest -n 4 --alluredir=allure-results
	allure serve allure-results

clean:
	rm -rf allure-results allure-report .pytest_cache
