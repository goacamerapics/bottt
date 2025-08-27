import os
from dataclasses import dataclass
from typing import List, Dict, Any
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


@dataclass
class SearchResult:
    source_id: str
    score: float
    snippet: str


class VectorStore:
    def __init__(self, persist_dir: str):
        self.persist_dir = persist_dir
        os.makedirs(self.persist_dir, exist_ok=True)
        self.stores: Dict[str, Dict[str, Any]] = {}
        self._load_all()

    def _session_path(self, session_id: str) -> str:
        return os.path.join(self.persist_dir, f"{session_id}.joblib")

    def _load_all(self):
        for f in os.listdir(self.persist_dir):
            if f.endswith('.joblib'):
                sid = f[:-7]
                self.stores[sid] = joblib.load(self._session_path(sid))

    def add_documents(self, session_id: str, pages: List[str], metadata: Dict[str, Any]):
        docs = [p for p in pages if p and p.strip()]
        if not docs:
            return
        if session_id not in self.stores:
            vectorizer = TfidfVectorizer(stop_words='english')
            X = vectorizer.fit_transform(docs)
            self.stores[session_id] = {
                'vectorizer': vectorizer,
                'matrix': X,
                'docs': docs,
                'metadata': [metadata for _ in docs],
            }
        else:
            store = self.stores[session_id]
            combined_docs = store['docs'] + docs
            vectorizer = TfidfVectorizer(stop_words='english')
            X = vectorizer.fit_transform(combined_docs)
            store['vectorizer'] = vectorizer
            store['matrix'] = X
            store['docs'] = combined_docs
            store['metadata'] += [metadata for _ in docs]
        joblib.dump(self.stores[session_id], self._session_path(session_id))

    def search(self, session_id: str, query: str, top_k: int = 5) -> List[SearchResult]:
        store = self.stores.get(session_id)
        if not store:
            return []
        vec = store['vectorizer'].transform([query])
        sims = cosine_similarity(vec, store['matrix'])[0]
        indices = sims.argsort()[::-1][:top_k]
        results = []
        for idx in indices:
            score = float(sims[idx])
            doc = store['docs'][idx]
            snippet = doc[:500]
            source_id = f"page-{idx+1}"
            results.append(SearchResult(source_id=source_id, score=score, snippet=snippet))
        return results
