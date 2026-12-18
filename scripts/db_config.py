from dotenv import load_dotenv 
from sqlalchemy import create_engine , URL ,text
import os

load_dotenv()

db_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", 5432)),
    database=os.getenv("DB_NAME")
)

engine = create_engine(db_url)

with engine.connect() as connection:
    result = connection.execute(
        text("SELECT current_database(), current_user")
    )

    print(result.fetchone())



