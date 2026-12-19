
import database


def test_create_table(monkeypatch, tmp_path):
    monkeypatch.setattr(
        database, "DB_PATH", tmp_path / "test.db"
    )

    database.create_table()

    assert (tmp_path / "test.db").exists()


def test_save_and_retrieve_research(monkeypatch, tmp_path):
    monkeypatch.setattr(
        database, "DB_PATH", tmp_path / "test.db"
    )

    database.create_table()

    research_id = database.save_research(
        "AI Agents",
        "Research report content",
        "Score: 8/10"
    )

    records = database.get_all_research()

    assert len(records) == 1
    assert records[0]["id"] == research_id
    assert records[0]["topic"] == "AI Agents"


def test_toggle_saved_report(monkeypatch, tmp_path):
    monkeypatch.setattr(
        database, "DB_PATH", tmp_path / "test.db"
    )

    database.create_table()

    research_id = database.save_research(
        "Testing AI",
        "Report content",
        "Score: 9/10"
    )

    database.toggle_saved(research_id)

    saved = database.get_saved_research()

    assert len(saved) == 1
    assert saved[0]["is_saved"] == 1
