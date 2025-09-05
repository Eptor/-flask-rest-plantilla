#!/usr/bin/env python3
# manage.py
import getpass
import click
from flask.cli import FlaskGroup
from app import create_app
from app.extensions import db
from app.models.user import User
from werkzeug.security import generate_password_hash


def make_app():
    # Lee FLASK_ENV o usa development por defecto
    return create_app()


cli = FlaskGroup(create_app=make_app)


@cli.command("create-db")
def create_db():
    """Crea las tablas en la base de datos (equivalente a upgrade inicial si no usas migraciones)."""
    db.create_all()
    click.echo("✅ Tablas creadas")


@cli.command("drop-db")
@click.confirmation_option(prompt="¿Seguro que quieres borrar TODAS las tablas?")
def drop_db():
    """Elimina TODAS las tablas."""
    db.drop_all()
    click.echo("🗑️  Tablas eliminadas")


@cli.command("seed")
def seed():
    """Inserta datos de ejemplo mínimos."""
    if not User.query.filter_by(email="demo@example.com").first():
        u = User(
            email="demo@example.com",
            name="Demo",
            password_hash=generate_password_hash("secret"),
            is_active=True,
        )
        db.session.add(u)
        db.session.commit()
        click.echo("🌱 Usuario demo creado: demo@example.com / secret")
    else:
        click.echo("🌱 Seed ya aplicado")


@cli.command("createsuperuser")
def createsuperuser():
    """Crea un usuario administrador básico desde la terminal."""
    email = click.prompt("Email")
    name = click.prompt("Nombre")
    password = getpass.getpass("Password: ")
    if User.query.filter_by(email=email).first():
        click.echo("⚠️  Ya existe un usuario con ese email")
        return
    u = User(
        email=email,
        name=name,
        password_hash=generate_password_hash(password),
        is_active=True,
    )
    db.session.add(u)
    db.session.commit()
    click.echo(f"👤 Usuario creado: {email}")


@cli.command("shellctx")
def shellctx():
    """Muestra cómo abrir shell con contexto."""
    click.echo("Usa:  flask --app wsgi shell")
    click.echo(
        "Contexto típico:\n  from app.extensions import db\n  from app.models.user import User"
    )


if __name__ == "__main__":
    cli()
