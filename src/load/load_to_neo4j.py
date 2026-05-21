from pathlib import Path
import pandas as pd
from neo4j import GraphDatabase
from src.config import settings

PROCESSED_DIR = Path("data/processed")


class Neo4jLoader:
    def __init__(self) -> None:
        self.driver = GraphDatabase.driver(
            settings.neo4j_uri,
            auth=(settings.neo4j_user, settings.neo4j_password),
        )

    def close(self) -> None:
        self.driver.close()

    def run_query(self, query: str, parameters: dict | None = None) -> None:
        with self.driver.session() as session:
            session.run(query, parameters or {})

    def create_constraints(self) -> None:
        constraints_path = Path("cypher/constraints.cypher")
        queries = constraints_path.read_text().split(";")

        for query in queries:
            query = query.strip()
            if query:
                self.run_query(query)

    def load_rows(self, filename: str) -> list[dict]:
        path = PROCESSED_DIR / filename

        if not path.exists():
            raise FileNotFoundError(f"Missing processed file: {path}")

        return pd.read_csv(path).fillna("").to_dict("records")

    def load_drugs(self) -> None:
        rows = self.load_rows("drugs.csv")

        query = """
        UNWIND $rows AS row
        MERGE (d:Drug {drug_id: row.drug_id})
        SET d.name = row.drug_name,
            d.max_phase = row.max_phase
        """

        self.run_query(query, {"rows": rows})

    def load_targets(self) -> None:
        rows = self.load_rows("targets.csv")

        query = """
        UNWIND $rows AS row
        MERGE (t:Target {target_id: row.target_id})
        SET t.name = row.target_name
        """

        self.run_query(query, {"rows": rows})

    def load_drug_target_relationships(self) -> None:
        rows = self.load_rows("drug_target_edges.csv")

        query = """
        UNWIND $rows AS row
        MATCH (d:Drug {drug_id: row.drug_id})
        MATCH (t:Target {target_id: row.target_id})
        MERGE (d)-[r:TARGETS]->(t)
        SET r.mechanism_of_action = row.mechanism_of_action,
            r.action_type = row.action_type
        """

        self.run_query(query, {"rows": rows})
        
    def load_genes(self) -> None:
        rows = self.load_rows("genes.csv")

        query = """
        UNWIND $rows AS row
        MERGE (g:Gene {uniprot_id: row.uniprot_id})
        SET g.symbol = row.gene_symbol,
            g.organism = row.organism
        """

        self.run_query(query, {"rows": rows})
        
    def load_target_gene_relationships(self) -> None:
        rows = self.load_rows("target_gene_edges.csv")

        query = """
        UNWIND $rows AS row
        MATCH (t:Target {target_id: row.target_id})
        MATCH (g:Gene {uniprot_id: row.uniprot_id})
        MERGE (t)-[:ENCODED_BY]->(g)
        """

        self.run_query(query, {"rows": rows})
        
    def load_diseases(self) -> None:
        rows = self.load_rows("diseases.csv")

        query = """
        UNWIND $rows AS row
        MERGE (d:Disease {disease_id: row.disease_id})
        SET d.name = row.disease_name
        """

        self.run_query(query, {"rows": rows})
        
    def load_disease_gene_relationships(self) -> None:
        rows = self.load_rows("disease_gene_edges.csv")

        query = """
        UNWIND $rows AS row
        MATCH (d:Disease {disease_id: row.disease_id})
        MERGE (g:Gene {symbol: row.gene_symbol})
        SET g.ensembl_gene_id = row.ensembl_gene_id
        MERGE (d)-[r:ASSOCIATED_WITH]->(g)
        SET r.score = row.association_score
        """

        self.run_query(query, {"rows": rows})

    def load_all(self) -> None:
        self.create_constraints()
        self.load_drugs()
        self.load_targets()
        self.load_genes()
        self.load_diseases()
        self.load_drug_target_relationships()
        self.load_target_gene_relationships()
        self.load_disease_gene_relationships()


def main() -> None:
    loader = Neo4jLoader()

    try:
        loader.load_all()
        print("Neo4j loading completed successfully.")
    finally:
        loader.close()


if __name__ == "__main__":
    main()
