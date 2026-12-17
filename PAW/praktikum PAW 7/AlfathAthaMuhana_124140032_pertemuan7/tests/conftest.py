"""Fixture pytest: aplikasi dijalankan lewat WebTest, tanpa server terpisah."""

import json

import pytest
from webtest import TestApp

from pyramid_catalog import main
from pyramid_catalog.models import Base, get_engine


@pytest.fixture()
def client(tmp_path):
    db_path = tmp_path / "test.sqlite"
    settings = {
        "sqlalchemy.url": f"sqlite:///{db_path.as_posix()}",
        "testing": True,
    }

    engine = get_engine(settings)
    Base.metadata.create_all(engine)

    test_app = TestApp(main({}, **settings))

    def request(method, path, payload=None, status=None):
        headers = {}
        body = None
        if payload is not None:
            body = json.dumps(payload).encode("utf-8")
            headers["Content-Type"] = "application/json"

        response = test_app.request(
            path,
            method=method,
            headers=headers,
            body=body,
            expect_errors=True,
        )

        if status is not None:
            assert response.status_code == status, (
                f"expected {status}, got {response.status_code}: {response.text}"
            )
        return response

    return request
