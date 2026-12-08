# \# Job Feed

# 

# A small Python job feed that filters fresher-friendly jobs from a dataset of 325 fictional job posts.

# 

# \## Features

# \- Filters fresher-friendly jobs

# \- Normalizes city names

# \- Removes duplicate job posts

# \- Searches jobs by city and role

# \- Sorts jobs by newest posting date

# \- Provides an HTTP API that returns JSON responses

# 

# \## Requirements

# \- Python 3.11 or later

# \- pytest (for testing)

# 

# \## Run the Project

# 

# Open PowerShell in the project folder and run:

# 

# &#x20;   python -m jobfeed.api

# 

# The API will run at:

# http://127.0.0.1:8000

# 

# \## Available API Endpoints

# 

# \- All fresher jobs: /jobs

# \- Jobs in Pune: /jobs?city=Pune

# \- Pune analyst jobs: /jobs?city=Pune\&q=analyst

# 

# \## Run Tests

# 

# Install pytest:

# 

# &#x20;   python -m pip install pytest

# 

# Run the tests:

# 

# &#x20;   python -m pytest -v

# 

# \## Tech Stack

# \- Python

# \- JSON

# \- http.server

# \- urllib.parse

# \- pytest

