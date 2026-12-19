
import pytest

from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import sessionmaker

import database
from app.db import Base
from app.models import Research


@pytest.fixture
def test_db(tmp_path, monkeypatch):
    db_path = tmp_path / "test.db"

    engine = create_engine(
        f"sqlite:///{db_path}",
        connect_args={"check_same_thread": False},
    )

    TestingSessionLocal = sessionmaker(
        bind=engine,
        autoflush=False,
        autocommit=False,
    )

    Base.metadata.create_all(bind=engine)

    monkeypatch.setattr(
        database,
        "SessionLocal",
        TestingSessionLocal,
    )

    yield engine

    engine.dispose()


def test_create_table(test_db):
    inspector = inspect(test_db)

    assert "research" in inspector.get_table_names()


def test_save_and_retrieve_research(test_db):
    research_id = database.save_research(
        "AI Agents",
        "Research report content",
        "Score: 8/10",
    )

    records = database.get_all_research()

    assert len(records) == 1
    assert records[0]["id"] == research_id
    assert records[0]["topic"] == "AI Agents"
    assert records[0]["report"] == "Research report content"


def test_toggle_saved_report(test_db):
    research_id = database.save_research(
        "Testing AI",
        "Report content",
        "Score: 9/10",
    )

    database.toggle_saved(research_id)

    saved = database.get_saved_research()

    assert len(saved) == 1
    assert saved[0]["is_saved"] is True

    database.toggle_saved(research_id)

    saved = database.get_saved_research()

    assert len(saved) == 0
