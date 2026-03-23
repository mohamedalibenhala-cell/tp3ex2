import sys
import os
from app.tasks import add_task, get_tasks
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"/app")))

def test_add_task():
    add_task("Learn docker")
    assert "Learn docker" in get_tasks()

def test_multiple_tasks():
    add_task("learn ci")
    add_task("learn devops")
    assert "learn ci" in get_tasks()
    assert "learn devops" in get_tasks()