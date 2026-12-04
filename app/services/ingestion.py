# Code related data ingestion / Chunking / Embedding / Storing in Vector Database

from pathlib import Path
from typing import Iterable # for type hinting, which is used to specify that the input to the ingest_files function is an iterable of file paths
from langchain_core.documents import Document # for representing documents, which is used to create Document objects from the ingested files
from langchain_text_splitters import RecursiveCharacterTextSplitter # for splitting text into chunks,
from langchain_community.document_loaders import PyPDFLoader, TextLoader # for loading documents from PDF and text files, which is used to read the contents of the ingested files
from docx import Document as DocxDocument # for loading documents from DOCX files, which is used to read the contents of the ingested files
from app.core.config import get_settings # for loading application settings, which is used to access configuration

SUPPORTED = {".pdf", ".txt", ".md", ".docx"} # supported file types for ingestion, which is used to filter the input files

def load_file(path: Path) -> list[Document]:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return PyPDFLoader(str(path)).load()
    if suffix in {".txt", ".md"}:
        return TextLoader(str(path), encoding="utf-8").load()
    if suffix == ".docx":
        doc = DocxDocument(str(path))
        text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
        return [Document(page_content=text, metadata={"source": str(path)})]
    raise ValueError(f"Unsupported file type: {suffix}") # for eg image is passed 



def chunk_documents(docs: Iterable[Document]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=900, chunk_overlap=120, add_start_index=True)
    return splitter.split_documents(list(docs))
