import os
from dotenv import load_dotenv

load_dotenv()


ARTIFACT_DIR: str = "artifacts"

PIPELINE_NAME: str = "eng_doth_translator"


SQL_URL = os.getenv("DATABASE_URL")
TABLE_NAME = os.getenv("TABLE_NAME")
MODEL_CKPT='google/flan-t5-large'
CHECKPOINT_PATH =os.path.join("checkpoints/checkpoint-3125")

