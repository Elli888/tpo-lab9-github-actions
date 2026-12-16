# ЛР №9 — GitHub Actions

Код и автотесты **перенесены из ЛР №6**. Проверка локально: `pip install -r requirements.txt && pytest -v`.

Публикация: создайте на GitHub публичный **пустой** репозиторий, затем из этой папки:
```
git init
git add .
git commit -m "Add tests and GitHub Actions"
git branch -M main
git remote add origin https://github.com/USERNAME/REPOSITORY.git
git push -u origin main
```
Замените USERNAME/REPOSITORY на свой адрес. Откройте вкладку Actions: workflow `TPO tests`, job `pytest`. Зелёная галочка появится **только после реального запуска на GitHub**; локальный код не может гарантировать статус внешнего сервиса.
