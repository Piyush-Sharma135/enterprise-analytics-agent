import os
import duckdb
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# 1. Verify DuckDB tables, row counts, and column counts
con = duckdb.connect("data/analytics.duckdb", read_only=True)
tables = [row[0] for row in con.execute("SHOW TABLES").fetchall()]
print(f"DuckDB OK ({len(tables)} tables):")
for table in tables:
    count = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    cols = [c[0] for c in con.execute(f"DESCRIBE {table}").fetchall()]
    print(f"  - {table}: {count:,} rows | {len(cols)} cols")
con.close()

# 2. Verify LLM API key (lists available models without generating tokens)
gemini_key = os.getenv("GEMINI_API_KEY")
openai_key = os.getenv("OPENAI_API_KEY")

if gemini_key:
    client = OpenAI(
        api_key=gemini_key,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    )
    models = [m.id for m in client.models.list().data[:5]]
    print("\nGemini API OK (OpenAI-compatible endpoint). Sample models:", models)
elif openai_key:
    client = OpenAI(api_key=openai_key)
    models = [m.id for m in client.models.list().data[:5]]
    print("\nOpenAI API OK. Sample models:", models)
else:
    print("\nNo GEMINI_API_KEY or OPENAI_API_KEY found in .env")