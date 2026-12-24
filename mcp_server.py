import argparse


from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings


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

from scripts.answer__config import MCP_HOST, MCP_PORT, MCP_STREAMABLE_HTTP_PATH
from scripts.answer__service import run_get_policy_context, run_search_policies


# Disable Host header validation to accept all domain names from Cloudflare Tunnel
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=False
)

mcp = FastMCP(
    "policy-rag-mcp-server",
    host=MCP_HOST,
    port=MCP_PORT,
    streamable_http_path=MCP_STREAMABLE_HTTP_PATH,
    transport_security=security,
)


@mcp.tool()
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


@mcp.tool()
def get_policy_context(
    doc_code: str,
    version: str,
    chunk_index: int,
    window: int = 1,
) -> str:
    """
    Lấy các chunk liền kề xung quanh chunk_index trong cùng tài liệu và phiên bản để mở rộng ngữ cảnh.
    Dùng khi chunk từ search_policies bị cụt ý hoặc cần đọc thêm điều khoản trước/sau.
    Trả về dữ liệu dạng CSV kèm các cột: chunk_id,doc_code,doc_title,version,section_path,chunk_index,is_center,content.
    """
    return run_get_policy_context(
        doc_code=doc_code,
        version=version,
        chunk_index=chunk_index,
        window=window,
    )


if __name__ == "__main__":
    print(f"Starting MCP server at {MCP_HOST}:{MCP_PORT} with streamable HTTP path '{MCP_STREAMABLE_HTTP_PATH}'...")
    mcp.run(transport="streamable-http")
