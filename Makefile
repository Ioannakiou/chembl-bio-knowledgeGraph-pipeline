install:
	pip install -r requirements.txt

start-neo4j:
	docker compose up -d

stop-neo4j:
	docker compose down

extract:
	python -m src.extract.fetch_chembl_mechanisms

transform:
	python -m src.transform.build_graph_tables

load:
	python -m src.load.load_to_neo4j

pipeline: extract transform load

api:
	uvicorn src.api.main:app --reload

format:
	black src tests

lint:
	ruff check src tests

test:
	pytest
