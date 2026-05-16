// Show graph sample
MATCH (d:Drug)-[r:TARGETS]->(t:Target)
RETURN d, r, t
LIMIT 50;

// Find targets of a specific drug
MATCH (d:Drug)-[r:TARGETS]->(t:Target)
WHERE toLower(d.name) CONTAINS "imatinib"
RETURN d.name AS drug,
       t.name AS target,
       r.action_type AS action_type,
       r.mechanism_of_action AS mechanism;

// Find drugs for a target
MATCH (d:Drug)-[r:TARGETS]->(t:Target)
WHERE toLower(t.name) CONTAINS "tyrosine"
RETURN d.name AS drug,
       t.name AS target,
       r.action_type AS action_type
LIMIT 25;

// Find highly developed drugs
MATCH (d:Drug)-[:TARGETS]->(t:Target)
WHERE toInteger(d.max_phase) = 4
RETURN d.name AS drug,
       t.name AS target
LIMIT 50;

// Most frequently targeted proteins
MATCH (d:Drug)-[:TARGETS]->(t:Target)
RETURN t.name AS target,
       count(d) AS number_of_drugs
ORDER BY number_of_drugs DESC
LIMIT 20;
