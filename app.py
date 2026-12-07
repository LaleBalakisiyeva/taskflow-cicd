"""TaskFlow: sadə tapşırıq idarəetmə modulu (SaaS tətbiqinin nümunəsi)."""


def add_task(tasks, title, priority="normal"):
    if not title or not title.strip():
        raise ValueError("Tapşırıq adı boş ola bilməz")
    if priority not in ("low", "normal", "high"):
        raise ValueError("Yanlış prioritet")
    task = {
        "id": len(tasks) + 1,
        "title": title.strip(),
        "priority": priority,
        "done": False,
    }
    tasks.append(task)
    return task


def complete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            return task
    raise KeyError(f"Tapşırıq tapılmadı: {task_id}")


def stats(tasks):
    total = len(tasks)
    done = sum(1 for task in tasks if task["done"])
    percent = round(done / total * 100, 1) if total else 0.0
    return {"total": total, "done": done, "percent": percent}
