from pathlib import Path

from langchain_community.document_loaders import PyMuPDFLoader


def extract_metadata(pdf_path: Path) -> dict:
    """
    Extract company name, policy name and document type
    from the folder structure and file name.
    """

    # Company name from folder
    company = pdf_path.parent.name.replace("_", " ")

    # File name without extension
    filename = pdf_path.stem
    filename_lower = filename.lower()

    # Detect document type
    if "policy" in filename_lower:
        document_type = "Policy Wording"

    elif "brochure" in filename_lower:
        document_type = "Brochure"

    elif "prospectus" in filename_lower:
        document_type = "Prospectus"

    elif "customer" in filename_lower or "cis" in filename_lower:
        document_type = "Customer Information Sheet"

    else:
        document_type = "Other"

    # Clean policy name
    policy = filename

    for word in [
        "Policy Wording",
        "policy wording",
        "Policy",
        "policy",
        "Wording",
        "wording",
        "Brochure",
        "brochure",
        "Prospectus",
        "prospectus",
        "Customer Information Sheet",
        "customer information sheet",
        "CIS",
        "cis",
    ]:
        policy = policy.replace(word, "")

    policy = (
        policy
        .replace("-", " ")
        .replace("_", " ")
        .replace("  ", " ")
        .strip()
    )

    return {
        "company": company,
        "policy": policy,
        "document_type": document_type,
    }


def load_pdf(pdf_path: Path):
    """
    Load a single PDF and attach custom metadata.
    """

    loader = PyMuPDFLoader(str(pdf_path))
    documents = loader.load()

    extra_metadata = extract_metadata(pdf_path)

    for doc in documents:
        doc.metadata.update(extra_metadata)

    return documents


def load_all_pdfs(folder: Path):
    """
    Load all PDFs recursively from the given folder.
    """

    documents = []

    pdf_files = sorted(folder.rglob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(f"No PDFs found in {folder}")

    print(f"\nFound {len(pdf_files)} PDF(s)\n")

    for pdf in pdf_files:
        print(f"Loading: {pdf.relative_to(folder)}")

        docs = load_pdf(pdf)

        documents.extend(docs)

    print(f"\nTotal Pages Loaded: {len(documents)}")

    return documents