import datetime
import decimal

from sqlalchemy import DateTime, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from db.database import Base


class UserRole(Base):
    __tablename__ = "user_role"
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), primary_key=True)
    role_id: Mapped[int] = mapped_column(ForeignKey("role.id"), primary_key=True)


class RolePrivileges(Base):
    __tablename__ = "role_privileges"
    role_id: Mapped[int] = mapped_column(ForeignKey("role.id"), primary_key=True)
    privileges_id: Mapped[int] = mapped_column(ForeignKey("privileges.id"), primary_key=True)


class Subscriptions(Base):
    __tablename__ = "subscriptions"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    price: Mapped[decimal.Decimal] = mapped_column(Numeric(10, 2), default=0.0)
    debit_date: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True))
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))

    user: Mapped["User"] = relationship(back_populates="subscriptions")


class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_name: Mapped[str]
    password_hash: Mapped[str]

    subscriptions: Mapped[list["Subscriptions"]] = relationship(
        back_populates="user",
    )
    roles: Mapped[list["Role"]] = relationship(
        secondary="user_role",
        back_populates="users",
    )


class Role(Base):
    __tablename__ = "role"
    id: Mapped[int] = mapped_column(primary_key=True)
    role: Mapped[str]

    users: Mapped[list["User"]] = relationship(
        secondary="user_role",
        back_populates="roles",
    )
    privileges: Mapped[list["Privileges"]] = relationship(
        secondary="role_privileges",
        back_populates="roles",
    )


class Privileges(Base):
    __tablename__ = "privileges"

    id: Mapped[int] = mapped_column(primary_key=True)
    priv_title: Mapped[str]

    roles: Mapped[list["Role"]] = relationship(
        secondary="role_privileges",
        back_populates="privileges",
    )
