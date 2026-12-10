from src import store
from src.types import AgentRun

def test_store_keeps_source_timestamp(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "DB_PATH", tmp_path / "runs.db")
    run = AgentRun("id", "qa", "answer", True, 1.2, 4, "2020-01-02 03:04:05")
    store.log_run(run)
    assert store.fetch_runs()[0].created_at == run.created_at, "daily-regression"
