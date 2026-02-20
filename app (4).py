import streamlit as st
from neo4j import GraphDatabase

driver = GraphDatabase.driver(
    "bolt://127.0.0.1:7687",
    auth=("neo4j", "neo4j123")
)

st.title("Cloud Cost Knowledge Graph")

query = st.text_input("Ask about cloud costs")

if query:
    with driver.session() as session:
        result = session.run("""
        MATCH (s:Service)<-[:HAS_SERVICE]-(r)<-[:INCURRED_BY]-(c)
        RETURN s.serviceName AS serviceName, SUM(c.amount) AS totalCost
        ORDER BY totalCost DESC
        LIMIT 5
        """)

        st.subheader("Top Cost Services:")
        for record in result:
            st.write(record["serviceName"], "-", record["totalCost"])