import csv
import io

SEARCH_COLUMNS = [
    "chunk_id",
    "doc_code",
    "doc_title",
    "version",
    "section_path",
    "chunk_index",
    "rrf_score",
    "content",
]

CONTEXT_COLUMNS = [
    "chunk_id",
    "doc_code",
    "doc_title",
    "version",
    "section_path",
    "chunk_index",
    "is_center",
    "content",
]


def rows_to_csv(columns: list[str], rows: list[dict]) -> str:
    """Chuyển danh sách bản ghi sang chuỗi CSV chuẩn RFC 4180 để tiết kiệm token."""
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(columns)
    for row in rows:
        writer.writerow([
            "" if row.get(col) is None else str(row.get(col))
            for col in columns
        ])
    output = buf.getvalue().strip()
    return output if output else ",".join(columns)
