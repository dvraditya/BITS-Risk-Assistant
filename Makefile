# Makefile

.PHONY: install run-backend run-frontend docker-build docker-run

install:
	uv sync

run-backend:
	uv run uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

run-frontend:
	uv run streamlit run frontend/app.py --server.port 8501 --server.address 0.0.0.0

test:
	uv run python test_api_mock.py

docker-build:
	docker-compose build

docker-run:
	docker-compose up
