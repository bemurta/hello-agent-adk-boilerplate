.PHONY: setup update run test eval clean

UV = uv

setup:
	$(UV) sync

update:
	$(UV) sync --upgrade

run:
	$(UV) run adk web

test:
	PYTHONPATH=. $(UV) run pytest -W ignore tests/test_agent.py

eval:
	PYTHONPATH=. $(UV) run adk eval hello_agent tests/hello_world.test.json

clean:
	rm -rf .venv .pytest_cache
