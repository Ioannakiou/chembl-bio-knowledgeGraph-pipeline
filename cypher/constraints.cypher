CREATE CONSTRAINT drug_id_unique IF NOT EXISTS
FOR (d:Drug)
REQUIRE d.drug_id IS UNIQUE;

CREATE CONSTRAINT target_id_unique IF NOT EXISTS
FOR (t:Target)
REQUIRE t.target_id IS UNIQUE;
