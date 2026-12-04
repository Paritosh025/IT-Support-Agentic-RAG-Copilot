from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException, Header # need to import Header for x_admin_key
from pydantic import BaseModel, Field # need to import Field for min_length and max_length
from app.core.config import get_settings
from app.rag.workflow import ask # final ask function and will invoke the graph
from app.rag.vectorstore import add_documents 
from app.services.ingestion import load_file, chunk_documents, SUPPORTED # need to import SUPPORTED for supported file types
from app.services.audit import write_audit # to write audit logs to the database

router = APIRouter(prefix="/api") # initializing the API router with a prefix of /api for all routes
settings = get_settings()

class ChatRequest(BaseModel):
    question: str = Field(min_length=2, max_length=3000)


@router.get("/health") # to check the health of the API, like if the API is running and the service is available
def health():
    return {"status": "ok", "service": settings.app_name}

# here we are defining the /chat endpoint which will accept a POST request with a JSON payload containing the question. It will invoke the ask function from the workflow module to get the answer and return it along with the source used, trace, citations, and rewritten query. It will also write the audit logs to the database using the write_audit function.
@router.post("/chat")
def chat(payload: ChatRequest):
    try:
        result = ask(payload.question)
        write_audit(payload.question, result["source_used"], result.get("trace", []))

        return {
            "answer": result["answer"],
            "source_used": result["source_used"],
            "trace": result.get("trace", []), # can be returned using it and to avoid KeyError if trace is not present in the result
            "citations": result.get("citations", []),
            "rewritten_query": result.get("current_query", payload.question),

        }

    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


# here we are defining the /ingest endpoint which will accept a POST request with a file upload and an x_admin_key header for authentication. It will check if the admin key is valid, if the file type is supported, and then it will save the file to the upload directory, load the file, chunk the documents, and add them to the vector store using the add_documents function. It will return a JSON response with the number of files indexed, chunks created, and ids created.
@router.post("/ingest") # async function to handle file upload and ingestion of documents into the vector store
async def ingest(file: UploadFile = File(...), x_admin_key: str = Header(default="")):
    if x_admin_key != settings.admin_api_key:
        raise HTTPException(status_code=401, detail="Invalid admin key")
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in SUPPORTED:
        raise HTTPException(status_code=400, detail=f"Supported: {', '.join(sorted(SUPPORTED))}")
    upload_dir = Path(settings.upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)
    dest = upload_dir / Path(file.filename).name
    dest.write_bytes(await file.read())
    docs = load_file(dest)
    chunks = chunk_documents(docs)
    ids = add_documents(chunks)
    return {"message": "Document indexed", "file": dest.name, "chunks": len(chunks), "ids_created": len(ids)}