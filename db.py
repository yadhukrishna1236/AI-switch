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


engine = create_engine("sqlite:///chat.db")
Base.metadata.create_all(engine)


def create_conversation():
    with Session(engine) as session:
        conversation=Conversation()
        session.add(conversation)
        session.commit()
        return conversation.id

def add_message(conversation_id, role, content, provider=None, model=None):
    with Session(engine) as session:
        session.add(Message(
            conversation_id=conversation_id,role=role,content=content,
            provider=provider,model=model,
        ))
        session.commit()


def get_messages(conversation_id):
    with Session(engine) as session:
        query = (
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.id)
        )
        return [{"role": m.role,"content": m.content} for m in session.scalars(query)]