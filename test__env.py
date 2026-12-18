import argparse
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Policy RAG MCP Server")
    parser.add_argument(
        "--env-file",
        default=".env",
        help="Đường dẫn tới file .env (mặc định: .env ngang hàng file chạy)",
    )
    args, _ = parser.parse_known_args()
    return args


_args = _parse_args()
_env_path = Path(_args.env_file)
if not _env_path.is_absolute():
    _env_path = (Path(__file__).resolve().parent / _env_path).resolve()
load_dotenv(dotenv_path=_env_path, override=True)

from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

from scripts.answer__config import MCP_HOST, MCP_PORT, MCP_STREAMABLE_HTTP_PATH
from scripts.answer__service import run_get_policy_context, run_search_policies

def search_policies(
    query: str,
    top_k: int = 5,
    doc_code: Optional[str] = None,
    version: Optional[str] = None,
) -> str:
    """
    Tìm kiếm quy định và chính sách nội bộ bằng Hybrid Search (Vector + Full-Text RRF).
    Luôn gọi tool này trước khi trả lời câu hỏi về quy định, điều kiện, hạn mức, thời gian hoặc quy trình.
    Trả về dữ liệu dạng CSV kèm các cột: chunk_id,doc_code,doc_title,version,section_path,chunk_index,rrf_score,content.
    """
    return run_search_policies(
        query=query,
        top_k=top_k,
        doc_code=doc_code,
        version=version,
    )


if __name__ == "__main__":
    search_policies(
        query="Điều kiện để được vay vốn là gì?",
        top_k=5,
        doc_code=None,
        version=None,
    )
    # print("connection string:postgresql://mcp_user:A&S^$hs*)13HMas#@@127.0.0.1:5432/rag_db")