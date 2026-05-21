from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseModel):
    neo4j_uri: str = os.getenv("NEO4J_URI")
    neo4j_user: str = os.getenv("NEO4J_USER")
    neo4j_password: str = os.getenv("NEO4J_PASSWORD")
    chembl_base_url: str = os.getenv("CHEMBL_BASE_URL")
    
    open_targets_graphql_url: str = os.getenv(
        "OPEN_TARGETS_GRAPHQL_URL",
        "https://api.platform.opentargets.org/api/v4/graphql",
    )


settings = Settings()

