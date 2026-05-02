"""CVE 向量存储"""
from typing import Optional


class CVEVectorStore:
    """CVE 语义向量存储"""

    def __init__(self, db_path: str = "./data/vectordb"):
        self.db_path = db_path
        self._collection = None

    def _get_collection(self):
        """获取或创建 ChromaDB collection"""
        if self._collection is None:
            try:
                import chromadb
                client = chromadb.PersistentClient(path=self.db_path)
                self._collection = client.get_or_create_collection(
                    name="cve_threats",
                    metadata={"hnsw:space": "cosine"},
                )
            except ImportError:
                raise ImportError("请安装 chromadb: pip install chromadb")
        return self._collection

    def add_cve(self, cve_id: str, description: str, metadata: dict = None):
        """添加 CVE 到向量库"""
        collection = self._get_collection()
        collection.add(
            documents=[description],
            metadatas=[metadata or {"cve_id": cve_id}],
            ids=[cve_id],
        )

    def search(self, query: str, n_results: int = 5) -> list[dict]:
        """语义搜索相关 CVE"""
        collection = self._get_collection()
        results = collection.query(query_texts=[query], n_results=n_results)
        return results

    def get_cve(self, cve_id: str) -> Optional[dict]:
        """获取指定 CVE"""
        collection = self._get_collection()
        results = collection.get(ids=[cve_id])
        return results
