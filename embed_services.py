import random
from neo4j import GraphDatabase

driver = GraphDatabase.driver("bolt://127.0.0.1:7687", auth=("neo4j","neo4j123"))

def random_vector(dim=384):
    return [random.random() for _ in range(dim)]

with driver.session() as session:
    result = session.run("MATCH (s:Service) RETURN id(s) as id")

    for record in result:
        session.run("""
        MATCH (s)
        WHERE id(s) = $id
        SET s.embedding = $embedding
        """, id=record["id"], embedding=random_vector())

driver.close()
print("Fake embeddings added.")