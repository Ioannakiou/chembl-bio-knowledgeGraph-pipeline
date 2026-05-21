CREATE CONSTRAINT drug_id_unique IF NOT EXISTS
FOR (d:Drug)
REQUIRE d.drug_id IS UNIQUE;

CREATE CONSTRAINT target_id_unique IF NOT EXISTS
FOR (t:Target)
REQUIRE t.target_id IS UNIQUE;

CREATE CONSTRAINT gene_uniprot_unique IF NOT EXISTS
FOR (g:Gene)
REQUIRE g.uniprot_id IS UNIQUE;

CREATE CONSTRAINT disease_id_unique IF NOT EXISTS
FOR (d:Disease)
REQUIRE d.disease_id IS UNIQUE;