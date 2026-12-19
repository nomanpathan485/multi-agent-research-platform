
from app.db import SessionLocal
from app.models import Research


def save_research(topic, report, critic_report):
    with SessionLocal() as db:
        research = Research(
            topic=topic,
            report=report,
            critic_report=critic_report,
        )
        db.add(research)
        db.commit()
        db.refresh(research)
        return research.id


def get_all_research():
    with SessionLocal() as db:
        records = (
            db.query(Research)
            .order_by(Research.created_at.desc())
            .all()
        )

        return [
            {
                "id": record.id,
                "topic": record.topic,
                "report": record.report,
                "critic_report": record.critic_report,
                "created_at": record.created_at,
                "is_saved": record.is_saved,
            }
            for record in records
        ]


def get_saved_research():
    with SessionLocal() as db:
        records = (
            db.query(Research)
            .filter(Research.is_saved.is_(True))
            .order_by(Research.created_at.desc())
            .all()
        )

        return [
            {
                "id": record.id,
                "topic": record.topic,
                "report": record.report,
                "critic_report": record.critic_report,
                "created_at": record.created_at,
                "is_saved": record.is_saved,
            }
            for record in records
        ]


def toggle_saved(research_id):
    with SessionLocal() as db:
        record = db.get(Research, research_id)

        if record is None:
            return False

        record.is_saved = not record.is_saved
        db.commit()
        return True
