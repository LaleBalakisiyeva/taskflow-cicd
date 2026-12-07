import pytest

from app import add_task, complete_task, stats


def test_add_task():
    tasks = []
    task = add_task(tasks, "Hesabat hazırla", "high")
    assert task["id"] == 1
    assert task["done"] is False
    assert len(tasks) == 1


def test_empty_title_raises_error():
    with pytest.raises(ValueError):
        add_task([], "   ")


def test_invalid_priority_raises_error():
    with pytest.raises(ValueError):
        add_task([], "Test", "urgent")


def test_complete_task_not_found():
    with pytest.raises(KeyError):
        complete_task([], 99)


def test_complete_and_stats():
    tasks = []
    add_task(tasks, "Birinci")
    add_task(tasks, "İkinci")
    complete_task(tasks, 1)
    assert stats(tasks) == {"total": 2, "done": 1, "percent": 50.0}
