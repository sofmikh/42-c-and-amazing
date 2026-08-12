.PHONY: install run debug clean lint lint-strict

install:
	pip install flake8 mypy build

run:
	python3 a_maze_ing.py config.txt

debug:
	python3 -m pdb a_maze_ing.py config.txt

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null; true
	find . -type d -name .mypy_cache -exec rm -rf {} + 2>/dev/null; true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null; true
	find . -type d -name dist -exec rm -rf {} + 2>/dev/null; true
	find . -type d -name build -exec rm -rf {} + 2>/dev/null; true

lint:
	flake8 a_maze_ing.py maze_generator.py
	mypy a_maze_ing.py maze_generator.py --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	flake8 a_maze_ing.py maze_generator.py
	mypy a_maze_ing.py maze_generator.py --strict
