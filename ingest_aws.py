import pandas as pd
from neo4j import GraphDatabase
import math



URI = "bolt://127.0.0.1:7687"
USERNAME = "neo4j"
PASSWORD = "neo4j123"

file_path = "aws_test-focus-00001.snappy_transformed-1.xls"



driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))



df = pd.read_excel(file_path)

print("Columns in dataset:")
print(df.columns)


df = df.dropna(subset=["ResourceId", "BillingAccountId"])


df = df.reset_index(drop=True)



def safe_value(value):
    if pd.isna(value):
        return None
    return value

def create_graph(tx, row):

    tx.run(
        """
        MERGE (b:BillingAccount {billingAccountId: $billingAccountId})
        MERGE (s:Service {serviceName: $serviceName})
        MERGE (r:Resource {resourceId: $resourceId})
        MERGE (c:CostRecord {costRecordId: $costRecordId})

        SET c.amount = $amount,
            c.currency = $currency,
            c.chargeCategory = $chargeCategory,
            c.chargeClass = $chargeClass,
            c.region = $region

        MERGE (r)-[:BELONGS_TO_BILLING_ACCOUNT]->(b)
        MERGE (r)-[:HAS_SERVICE]->(s)
        MERGE (c)-[:INCURRED_BY]->(r)
        """,
        billingAccountId=str(row["BillingAccountId"]),
        serviceName=safe_value(row.get("ServiceName")),
        resourceId=str(row["ResourceId"]),
        costRecordId=str(row.name),
        amount=safe_value(row.get("BilledCost")),
        currency=safe_value(row.get("BillingCurrency")),
        chargeCategory=safe_value(row.get("ChargeCategory")),
        chargeClass=safe_value(row.get("ChargeClass")),
        region=safe_value(row.get("RegionName")),
    )


with driver.session() as session:
    for index, row in df.iterrows():
        session.execute_write(create_graph, row)

driver.close()

print("Data ingestion completed successfully.")