from pathlib import Path

# ============================
# Project Directories
# ============================

# Root project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Data folders
DATA_DIR = BASE_DIR / "data"
RAW_POLICY_DIR = DATA_DIR / "raw_policies"
PROCESSED_DIR = DATA_DIR / "processed"

# Vector database
VECTOR_DB_DIR = BASE_DIR / "vector_db"

# ============================
# Embedding Model
# ============================

EMBEDDING_MODEL =  "BAAI/bge-base-en-v1.5"

# ============================
# Text Chunking
# ============================

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200