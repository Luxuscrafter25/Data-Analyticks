import pytest
from app import create_app
from app.extensions import db

@pytest.fixture()
def client():
    app = create_app("testing")
    with app.test_client() as client:
        yield client
    with app.app_context():
        db.drop_all()
