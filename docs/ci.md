# CI-процес (GitHub Actions)

- `.github/workflows/ci.yml` - основний workflow (`build-n-test` -> `docker-pack-n-push`).
- `.github/workflows/docker-pack-n-push.yml` - reusable workflow для Docker-образу.
- Тригер: push у `main`, `feature/**`, `bugfix/**`; зміни лише в `docs/` або `README.md` CI не запускають.
- `main` - образ публікується в Docker Hub; інші гілки - образ зберігається в артефактах workflow.
- Перевірка: зміни в docs/ не запускають CI.
