# ChEMBL Biomedical Knowledge Graph Pipeline

An end-to-end biomedical data engineering project that integrates drug-target mechanisms from ChEMBL with disease-gene associations from Open Targets into a Neo4j knowledge graph.

The pipeline extracts, transforms, enriches, and loads biomedical entities into a graph structure that supports biological exploration and translational research questions.

---

## Project Overview

This project builds a biomedical knowledge graph connecting:

- drugs
- protein targets
- genes
- diseases

using publicly available bioinformatics resources.

The graph integrates:

- pharmacological mechanisms from ChEMBL
- disease-associated genes from Open Targets
- protein-to-gene mappings
- graph relationships modeled in Neo4j

---

## Knowledge Graph Model

```text
(:Drug)-[:TARGETS]->(:Target)-[:ENCODED_BY]->(:Gene)<-[:ASSOCIATED_WITH]-(:Disease)
```

### Node Types

- `Drug`
- `Target`
- `Gene`
- `Disease`

### Relationship Types

- `TARGETS`
- `ENCODED_BY`
- `ASSOCIATED_WITH`

---

## Biological Use Case

This graph enables exploration of biologically meaningful questions such as:

- Which drugs target proteins encoded by genes associated with breast cancer?
- Which genes are targeted by the highest number of approved drugs?
- Which targets are involved in disease-associated pathways?
- Which disease-associated genes have existing therapeutic interventions?

---

## Example Biological Query

```cypher
MATCH (disease:Disease)-[:ASSOCIATED_WITH]->(gene:Gene)
<-[:ENCODED_BY]-(target:Target)
<-[:TARGETS]-(drug:Drug)

RETURN disease.name,
       gene.symbol,
       target.name,
       drug.name
LIMIT 25;
```

This query identifies drugs targeting proteins encoded by genes associated with breast cancer.

---

## Technologies Used

- Python 3.12
- Pandas
- Requests
- Neo4j
- Cypher
- Docker
- Pytest
- ChEMBL API
- Open Targets GraphQL API
- VS Code
- WSL2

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
├── docs/
│   └── images/
│
├── docker-compose.yml
├── requirements.txt
├── pytest.ini
└── README.md
```

---

## Data Sources

### ChEMBL

Used for:

- drug-target relationships
- mechanism of action
- pharmacological metadata
- target identifiers

Source:

https://www.ebi.ac.uk/chembl/

---

### Open Targets

Used for:

- disease-gene associations
- disease relevance scores
- gene identifiers

Source:

https://platform.opentargets.org/

---

## Pipeline Workflow

### 1. Extract ChEMBL Mechanism Data

```bash
python -m src.extract.fetch_chembl_mechanisms
```

Retrieves:

- molecule IDs
- target IDs
- mechanism of action
- action type
- clinical phase

Output:

```text
data/raw/chembl_mechanisms_raw.csv
```

---

### 2. Enrich ChEMBL Metadata

```bash
python -m src.extract.enrich_chembl_metadata
```

Adds:

- drug names
- target names

Output:

```text
data/raw/chembl_mechanisms_enriched.csv
```

---

### 3. Extract Target-Gene Metadata

```bash
python -m src.extract.enrich_target_gene_metadata
```

Adds:

- UniProt accessions
- gene symbols
- organism metadata

Output:

```text
data/raw/chembl_target_gene_metadata.csv
```

---

### 4. Extract Disease-Gene Associations

```bash
python -m src.extract.fetch_open_targets_disease_associations
```

Retrieves disease-associated genes from Open Targets.

Current implementation focuses on:

- breast cancer

Output:

```text
data/raw/open_targets_breast_cancer_associations.csv
```

---

### 5. Transform Data into Graph Tables

```bash
python -m src.transform.build_graph_tables
```

Creates:

- drugs.csv
- targets.csv
- genes.csv
- diseases.csv
- drug_target_edges.csv
- target_gene_edges.csv
- disease_gene_edges.csv

---

### 6. Load into Neo4j

```bash
python -m src.load.load_to_neo4j
```

Loads:

- nodes
- relationships
- constraints

using Cypher and Neo4j MERGE operations.

---

## Neo4j Setup

### Start Neo4j

```bash
docker compose up -d
```

### Check Running Containers

```bash
docker ps
```

### Stop Neo4j

```bash
docker compose down
```

---

## Neo4j Browser

Open:

```text
http://localhost:7474
```

---

## Example Cypher Queries

### Drugs targeting disease-associated genes

```cypher
MATCH (disease:Disease)-[:ASSOCIATED_WITH]->(gene:Gene)
<-[:ENCODED_BY]-(target:Target)
<-[:TARGETS]-(drug:Drug)

RETURN disease.name,
       gene.symbol,
       drug.name
LIMIT 25;
```

---

### Most targeted genes

```cypher
MATCH (drug:Drug)-[:TARGETS]->(:Target)-[:ENCODED_BY]->(gene:Gene)

RETURN gene.symbol,
       count(drug) AS number_of_drugs

ORDER BY number_of_drugs DESC
LIMIT 20;
```

---

### Disease-associated genes with highest association scores

```cypher
MATCH (d:Disease)-[r:ASSOCIATED_WITH]->(g:Gene)

RETURN d.name,
       g.symbol,
       r.score

ORDER BY r.score DESC
LIMIT 20;
```

---

### Graph Visualization Query

```cypher
MATCH (d:Disease)-[:ASSOCIATED_WITH]->(g:Gene)
<-[:ENCODED_BY]-(t:Target)
<-[:TARGETS]-(drug:Drug)

RETURN d,g,t,drug
LIMIT 50;
```

---

## Knowledge Graph Visualization

Add Neo4j screenshot here:

```text
docs/images/knowledge_graph.png
```

Markdown image reference:

```markdown
![Knowledge Graph](docs/images/knowledge_graph.png)
```

---

## Running Tests

```bash
pytest
```

---

## Engineering Challenges Solved

During development the project addressed several real-world data engineering and bioinformatics challenges:

- WSL environment setup
- Docker integration
- Neo4j containerization
- API schema inconsistencies
- identifier mapping between biomedical resources
- incremental graph enrichment
- graph schema evolution
- ETL debugging
- missing metadata handling
- Cypher relationship modeling

---

## Current Dataset

Current graph includes:

- Drug nodes
- Target nodes
- Gene nodes
- Disease nodes
- Drug-target relationships
- Target-gene relationships
- Disease-gene associations

---

## Future Improvements

Planned extensions include:

- pathway integration (Reactome)
- UniProt enrichment
- FastAPI backend
- graph algorithms
- drug repurposing analysis
- visualization dashboard
- multi-disease support
- graph embeddings
- GDS algorithms
- deployment pipeline

---

## Why I Built This

This project was built to strengthen practical experience in:

- biomedical data engineering
- bioinformatics infrastructure
- knowledge graphs
- graph databases
- backend engineering
- translational bioinformatics

while combining biological reasoning with scalable data pipeline design.

---

## References

### ChEMBL

https://www.ebi.ac.uk/chembl/

### Open Targets

https://platform.opentargets.org/

### Neo4j

https://neo4j.com/