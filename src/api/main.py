from fastapi import FastAPI
from neo4j import GraphDatabase
from src.config import settings

app = FastAPI(title="ChEMBL Biomedical Knowledge Graph API")

driver = GraphDatabase.driver(
    settings.neo4j_uri,
    auth=(settings.neo4j_user, settings.neo4j_password),
)


@app.get("/")
def root():
    return {"message": "ChEMBL Biomedical Knowledge Graph API"}


@app.get("/drugs/{drug_name}/targets")
def get_targets_for_drug(drug_name: str):
    query = """
    MATCH (d:Drug)-[r:TARGETS]->(t:Target)
    WHERE toLower(d.name) CONTAINS toLower($drug_name)
    RETURN d.name AS drug,
           t.name AS target,
           r.action_type AS action_type,
           r.mechanism_of_action AS mechanism
    LIMIT 25
    """

    with driver.session() as session:
        result = session.run(query, drug_name=drug_name)
        return [record.data() for record in result]


@app.get("/targets/search")
def search_targets(keyword: str):
    query = """
    MATCH (d:Drug)-[r:TARGETS]->(t:Target)
    WHERE toLower(t.name) CONTAINS toLower($keyword)
    RETURN t.name AS target,
           collect(DISTINCT d.name)[0..10] AS example_drugs,
           count(DISTINCT d) AS number_of_drugs
    ORDER BY number_of_drugs DESC
    LIMIT 20
    """

    with driver.session() as session:
        result = session.run(query, keyword=keyword)
        return [record.data() for record in result]
