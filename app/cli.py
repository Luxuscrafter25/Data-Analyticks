import click
from flask.cli import with_appcontext
from app.services.seed_service import seed_demo_data

def register_commands(app):
    @app.cli.command("seed")
    @with_appcontext
    def seed():
        """Insert the sample dataset if the database is empty."""
        seed_demo_data()
        click.echo("Demo data is ready.")
