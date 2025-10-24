from automopy.celery_app import celery_app
import pytest

@pytest.fixture(autouse=True, scope="session")
def celery_eager():
    celery_app.conf.update(
        task_always_eager=True,
        task_eager_propagates=False,   # <<< mude para False
        broker_url="memory://",
        result_backend="cache+memory://",
    )
