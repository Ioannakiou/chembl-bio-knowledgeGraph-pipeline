# ChEMBL Biomedical Knowledge Graph Pipeline

An end-to-end bioinformatics data pipeline that extracts drug-target mechanism data from ChEMBL, transforms it into graph-ready datasets, and loads it into Neo4j for biological relationship exploration.

This project demonstrates data engineering, knowledge graph modeling, and backend development skills applied to biomedical datasets.

---

## Project Goal

The goal of this project is to build a reproducible pipeline that:

- extracts pharmacological mechanism data from ChEMBL
- transforms raw API responses into graph-ready entities and relationships
- loads the data into Neo4j
- enables graph exploration through Cypher queries
- serves as a foundation for future disease-drug-target analysis

---

## Biological Use Case

This project models the following relationship:

```text
(:Drug)-[:TARGETS]->(:Target)
```

Each relationship stores:

- mechanism of action
- action type
- clinical development phase

Example biological questions:

- Which drugs target kinase proteins?
- Which proteins are targeted by the largest number of drugs?
- What mechanisms of action are most common among approved drugs?
- Which drugs target a specific protein family?

---

## Tech Stack

- Python 3.12
- Pandas
- ChEMBL API
- Neo4j
- Cypher
- Docker
- Pytest
- WSL
- VS Code

---

## Project Architecture

```text
chembl-bio-kg-pipeline/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── extract/
│   ├── transform/
│   ├── load/
│   ├── api/
│   └── config.py
│
├── cypher/
├── tests/
├── docker-compose.yml
├── requirements.txt
├── pytest.ini
└── README.md
```

---

## Data Pipeline Workflow

### 1. Extract

Pull mechanism data from ChEMBL API:

```bash
python -m src.extract.fetch_chembl_mechanisms
```

This retrieves:

- molecule IDs
- target IDs
- mechanism of action
- action type
- max clinical phase

Raw output:

```text
data/raw/chembl_mechanisms_raw.csv
```

---

### 2. Transform

Convert raw ChEMBL records into graph-ready datasets:

```bash
python -m src.transform.build_graph_tables
```

Generated files:

- `drugs.csv`
- `targets.csv`
- `drug_target_edges.csv`

Current dataset size:

- 799 Drug nodes
- 226 Target nodes
- 1000 Drug-target relationships

---

### 3. Load

Load transformed data into Neo4j:

```bash
python -m src.load.load_to_neo4j
```

This step:

- creates Neo4j constraints
- loads nodes
- loads relationships
- prevents duplicate entities

---

### 4. Query

Explore graph relationships inside Neo4j browser.

Neo4j Browser:

```text
http://localhost:7474
```

---

## Setup Instructions

### Clone repository

```bash
git clone https://github.com/YOUR_USERNAME/chembl-bio-kg-pipeline.git
cd chembl-bio-kg-pipeline
```

### Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure environment variables

Create `.env` file:

```env
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=password123
CHEMBL_BASE_URL=https://www.ebi.ac.uk/chembl/api/data
```

---

## Running Neo4j

Start Neo4j container:

```bash
docker compose up -d
```

Check running containers:

```bash
docker ps
```

Stop container:

```bash
docker compose down
```

Neo4j Browser:

```text
http://localhost:7474
```

---

## Example Cypher Queries

### Find targets for a specific drug

```cypher
MATCH (d:Drug)-[r:TARGETS]->(t:Target)
WHERE toLower(d.name) CONTAINS "imatinib"
RETURN d.name, t.name, r.action_type;
```

### Most frequently targeted proteins

```cypher
MATCH (d:Drug)-[:TARGETS]->(t:Target)
RETURN t.name, count(d) AS number_of_drugs
ORDER BY number_of_drugs DESC
LIMIT 20;
```

### Show graph structure

```cypher
MATCH (d:Drug)-[r:TARGETS]->(t:Target)
RETURN d, r, t
LIMIT 50;
```

---

## Testing

Run unit tests:

```bash
pytest
```

---

## Challenges Encountered

During development I encountered and resolved:

- WSL virtual environment setup issues
- Docker credential configuration issues
- ChEMBL schema mismatches
- missing molecule/target names in API responses
- pytest import path issues

These reflect real-world debugging scenarios common in data engineering workflows.

---

## Future Improvements

- integrate Open Targets disease associations
- integrate Reactome pathways
- enrich target metadata using UniProt
- add FastAPI endpoints
- implement graph algorithms for target prioritization
- deploy API
- build a frontend dashboard

Future graph model:

```text
Disease → Gene ← Drug
Gene → Pathway
```

---

## Why I Built This

My background combines bioinformatics, healthcare data systems, and graph databases.

This project was built to strengthen my portfolio in:

- bioinformatics engineering
- biomedical data engineering
- knowledge graphs
- backend development
- computational biology infrastructure