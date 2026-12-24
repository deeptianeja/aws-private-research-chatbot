
from ingestion import get_ingestion_status

job_id = "307PJIC"

result = get_ingestion_status(job_id)


print("Result:", result)
print("Result type:", type(result))
print("Ingestion status:", result)