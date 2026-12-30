import os
from dotenv import load_dotenv
from sqlalchemy import ForeignKey, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class Conversation(Base):
    __tablename__="conversations"

    id:Mapped[int]=mapped_column(primary_key=True)

class Message(Base):
    __tablename__="messages"

    id: Mapped[int]=mapped_column(primary_key=True)
    conversation_id:Mapped[int]=mapped_column(ForeignKey("conversations.id"))
    role:Mapped[str]
    content:Mapped[str]
    provider:Mapped[str | None]
    model:Mapped[str | None]

load_dotenv()
url = os.getenv("DATABASE_URL", "sqlite:///chat.db")
url = url.replace("postgresql://", "postgresql+psycopg://", 1)
engine = create_engine(url, pool_pre_ping=True)
Base.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session


def create_conversation(session):
    conversation = Conversation()
    session.add(conversation)
    session.commit()
    return conversation.id


def add_message(session, conversation_id, role, content, provider=None, model=None):
    session.add(Message(
        conversation_id=conversation_id, role=role, content=content,
        provider=provider, model=model,
    ))
    session.commit()


def get_messages(session, conversation_id):
    query = (
        select(Message)
        .where(Message.conversation_id == conversation_id)
        .order_by(Message.id)
    )
    return [{"role": m.role, "content": m.content} for m in session.scalars(query)]