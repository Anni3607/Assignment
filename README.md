Cloud Cost Knowledge Graph using Ontology & Neo4j

1. Objective

This project implements a Cloud Cost Knowledge Base using an ontology-driven approach and a Neo4j knowledge graph. The system models cloud billing data using structured concepts derived from FOCUS 1.0 specifications and enables analytical querying with semantic enrichment.

The implementation combines:

Ontology design aligned with cloud cost concepts
Neo4j-based knowledge graph construction
Vector embeddings for semantic search capability
A Streamlit UI for interactive querying
The primary objective is to represent cloud billing data in a semantically structured graph and support meaningful cost analysis through graph traversal and aggregation queries.

2. System Architecture
Technology Stack

Language: Python 3.11
Graph Database: Neo4j Desktop
Embedding Model: sentence-transformers (all-MiniLM-L6-v2)
Vector Index: Neo4j native vector index

UI Framework: Streamlit

Architecture Workflow
The AWS billing dataset is ingested using ingest_aws.py.
Structured nodes and relationships are created in Neo4j according to the defined ontology.
Service node embeddings are generated using the SentenceTransformers model.
A vector index is created on Service nodes for semantic retrieval support.
The Streamlit application connects to Neo4j and executes cost aggregation queries to display results interactively.

3. Ontology Design

The ontology is designed around FOCUS 1.0 cloud cost concepts, mapping billing data into structured semantic entities.

Core Classes Implemented
CostRecord

Properties:

amount
currency
region
chargeCategory
chargeClass
BillingAccount

Properties:

billingAccountId
Resource

Properties:

resourceId
Service

Properties:

serviceName
embedding (384-dimensional vector)

Location

Properties:

regionName
Charge

Properties:

chargeCategory
chargeClass
TimeFrame

Properties:

billingPeriodStart
billingPeriodEnd

These classes form the foundational semantic model for cost attribution and analysis.

4. Knowledge Graph Schema
The ontology is implemented in Neo4j using structured relationships that represent real-world billing dependencies.

Implemented Relationships

(CostRecord)-[:BELONGS_TO_BILLING_ACCOUNT]->(BillingAccount)

(CostRecord)-[:INCURRED_BY]->(Resource)

(Resource)-[:HAS_SERVICE]->(Service)

(CostRecord)-[:IN_LOCATION]->(Location)

(CostRecord)-[:HAS_CHARGE]->(Charge)

(CostRecord)-[:IN_BILLING_PERIOD]->(TimeFrame)

This schema models cost ownership, service usage, billing context, geography, and charge classification.

5. Graph Constraints and Indexing
Uniqueness Constraints

To ensure data integrity, the following constraints are applied:

billingAccountId is unique
resourceId is unique
serviceName is unique
regionName is unique
Vector Index Creation

A vector index is created on the Service node embeddings:

CREATE VECTOR INDEX service_embedding_index
FOR (s:Service)
ON s.embedding
OPTIONS {
  indexConfig: {
    `vector.dimensions`: 384,
    `vector.similarity_function`: 'cosine'
  }
};

This enables future semantic search capabilities.

6. Data Ingestion

More than 1000 billing records from the provided dataset are ingested into the system.
Only structured metadata is stored in Neo4j, while raw data handling and preprocessing are performed in Python during ingestion.

The ingestion script used:

ingest_aws.py

7. Vector Embedding Layer

Service nodes are enriched with embeddings generated using:

all-MiniLM-L6-v2

Each Service node stores a 384-dimensional embedding vector under the embedding property.

Verification query:

MATCH (s:Service)
RETURN s.serviceName, size(s.embedding);

8. Retrieval and Query Capability

The current system supports:

Graph traversal queries
Aggregation-based analytics
Vector index infrastructure for semantic expansion

Example Analytics Queries:

Top Cost Services

MATCH (s:Service)<-[:HAS_SERVICE]-(r)<-[:INCURRED_BY]-(c)
RETURN s.serviceName, SUM(c.amount) AS totalCost
ORDER BY totalCost DESC
LIMIT 5;

Top 5 Expensive Resources

MATCH (r:Resource)<-[:INCURRED_BY]-(c)
RETURN r.resourceId, SUM(c.amount) AS totalCost
ORDER BY totalCost DESC
LIMIT 5;

Cost by Region

MATCH (l:Location)<-[:IN_LOCATION]-(c)
RETURN l.regionName, SUM(c.amount) AS totalCost
ORDER BY totalCost DESC;

9. Streamlit Demo Application

The interactive UI is implemented in:

app.py

Run using:

python -m streamlit run app.py

Features include:

Text input to trigger query execution
Real-time Neo4j connection
Display of aggregated cost results
Interactive user interface

10. Project Structure
ingest_aws.py
embed_services.py
app.py
OntologyDesign.pdf
README.md

11. Evaluation Alignment

This implementation demonstrates:

Ontology modeling based on cloud cost concepts
Structured knowledge graph schema design
Node and relationship construction in Neo4j
Embedding integration for semantic enrichment
Vector indexing capability
Streamlit-based interactive demo
Analytical query execution

12. Future Enhancements

Potential extensions include:
Complete FOCUS 1.0 column mapping
Vendor-specific attribute modeling
CostAllocation entity modeling
Hybrid retrieval combining vector and graph traversal
Full RAG pipeline with LLM integration
REST API implementation using FastAPI

Conclusion

This project successfully models cloud billing data as a structured knowledge graph enriched with semantic embeddings. The system enables cost analysis through graph-based queries and provides an interactive Streamlit interface for user exploration. It demonstrates a practical ontology-driven approach to cloud cost intelligence using Neo4j.
