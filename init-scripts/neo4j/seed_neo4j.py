import os
import time
import logging
from neo4j import GraphDatabase

# Configure Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("Neo4jSeeder")

# Environment Variables
NEO4J_URI = os.getenv("NEO4J_URI", "bolt://neo4j:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "toolbox_secret_2024")

def wait_for_neo4j(driver, retries=30, delay=2):
    """Wait for Neo4j to be ready."""
    logger.info(f"Connecting to Neo4j at {NEO4J_URI}...")
    for i in range(retries):
        try:
            driver.verify_connectivity()
            logger.info("✅ Neo4j is ready!")
            return True
        except Exception as e:
            logger.warning(f"Waiting for Neo4j... ({i+1}/{retries}) - {e}")
            time.sleep(delay)
    return False

def seed_data(driver):
    """Seed Neo4j with Graph data linked to Postgres IDs."""
    with driver.session() as session:
        # Clear existing data
        session.run("MATCH (n) DETACH DELETE n")
        logger.info("🧹 Database cleared.")

        # Create Users
        session.run("""
        CREATE (:User {id: 1, name: 'Jack Rock'})
        CREATE (:User {id: 2, name: 'Jill Jazz'})
        """)

        # Create Albums (Nodes must match Postgres IDs for coherence)
        # Album 1: For Those About To Rock (AC/DC)
        # Album 4: Let There Be Rock (AC/DC)
        # Album 6: Jagged Little Pill (Alanis)
        session.run("""
        CREATE (:Album {id: 1, title: 'For Those About To Rock We Salute You'})
        CREATE (:Album {id: 4, title: 'Let There Be Rock'})
        CREATE (:Album {id: 6, title: 'Jagged Little Pill'})
        """)

        # Create Relationships: LISTENED_TO
        session.run("""
        MATCH (u:User {id: 1}), (a:Album {id: 1}) CREATE (u)-[:LISTENED_TO {date: '2023-01-01'}]->(a)
        """)
        session.run("""
        MATCH (u:User {id: 1}), (a:Album {id: 4}) CREATE (u)-[:LISTENED_TO {date: '2023-01-02'}]->(a)
        """)
        session.run("""
        MATCH (u:User {id: 2}), (a:Album {id: 6}) CREATE (u)-[:LISTENED_TO {date: '2023-01-05'}]->(a)
        """)

        # Create Reviews (Graph-only data attached to Relational entities)
        session.run("""
        MATCH (a:Album {id: 1})
        CREATE (:Review {rating: 5, comment: 'Absolute classic!'})-[:ABOUT]->(a)
        """)
        session.run("""
        MATCH (a:Album {id: 6})
        CREATE (:Review {rating: 4, comment: 'Great lyrics.'})-[:ABOUT]->(a)
        """)

        logger.info("✅ Graph data created successfully!")
        
        # Verify
        result = session.run("MATCH (n) RETURN count(n) AS count")
        count = result.single()["count"]
        logger.info(f"📊 Total nodes in graph: {count}")

def main():
    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
    try:
        if wait_for_neo4j(driver):
            seed_data(driver)
        else:
            logger.error("❌ Could not connect to Neo4j.")
            exit(1)
    finally:
        driver.close()

if __name__ == "__main__":
    main()
