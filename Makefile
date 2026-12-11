# STAT 159 Final Project
# Berkeley Traffic Safety and Police Activity

ENV_NAME ?= stat159-final
PYTHON ?= conda run --no-capture-output -n $(ENV_NAME) python
KERNEL ?= $(ENV_NAME)

.DEFAULT_GOAL := all

.PHONY: all env download clean-data test analysis report

# Reproduce the complete analysis
all: report

# Create or update the project environment
env:
	conda env update --name $(ENV_NAME) --file environment.yml --prune
	conda run --no-capture-output -n $(ENV_NAME) python -m ipykernel install --user --name $(ENV_NAME) --display-name "Python (STAT 159 Final)"

# Download raw datasets
download:
	$(PYTHON) -m scripts.download_data

# Clean calls for service and collision data
clean-data: download
	$(PYTHON) -m scripts.clean_calls
	$(PYTHON) -m scripts.clean_collisions

# Run automated tests
test:
	$(PYTHON) -m pytest -v

# Execute all four research analysis notebooks
analysis: clean-data test
	$(PYTHON) -m scripts.run_notebook notebooks/02_stops_collisions.ipynb --kernel $(KERNEL)
	$(PYTHON) -m scripts.run_notebook notebooks/04_calls_stops.ipynb --kernel $(KERNEL)
	$(PYTHON) -m scripts.run_notebook notebooks/calls_analysis.ipynb --kernel $(KERNEL)
	$(PYTHON) -m scripts.run_notebook notebooks/collisions_analysis.ipynb --kernel $(KERNEL)

# Execute the main narrative notebook
report: analysis
	$(PYTHON) -m scripts.run_notebook main_notebook.ipynb --kernel $(KERNEL)