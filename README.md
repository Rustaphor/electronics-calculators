# electronics-calculators

![License](https://img.shields.io/badge/License-MIT-darkgreen?logo=opensourceinitiative)
![Python project](https://img.shields.io/badge/Python-v3.12-blue?logo=python)
![Jupyter Notebook](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter)

Набор [Jupyter-блокнотов][4] и _IPython_-калькуляторов для проектирования электронных
устройств и проведения исследований. Каждый блокнот помещен в свою собственную директорию.

## Содержание

- [electronics-calculators](#electronics-calculators)
  - [Содержание](#содержание)
  - [Quick Start. Как быстро запустить блокноты Jupyter](#quick-start-как-быстро-запустить-блокноты-jupyter)
    - [Вариант I. Запуск на локальной машине Jupyter Desktop](#вариант-i-запуск-на-локальной-машине-jupyter-desktop)
    - [Вариант II. Запуск на локальной машине в окружении venv](#вариант-ii-запуск-на-локальной-машине-в-окружении-venv)
    - [Вариант III. Запуск на локальной машине в окружении Miniconda](#вариант-iii-запуск-на-локальной-машине-в-окружении-miniconda)
    - [Вариант IV. Запуск в Docker-контейнерах](#вариант-iv-запуск-в-docker-контейнерах)
    - [Запуск удалённо (Dev Containers / GitHub Codespaces)](#запуск-удалённо-dev-containers--github-codespaces)

## Quick Start. Как быстро запустить блокноты Jupyter

Независимо от способа сперва нужно скопировать файлы блокнота. Проще всего клонировать репозиторий целиком, в этом случае копироваться будут все файлы и другие блокноты, которые Вам, например, не нужны. Ниже рассмотрен пример копирования локально на компьютер одного интересующего блокнота:

```bash
git clone --filter=blob:none --sparse https://github.com/Rustaphor/electronics-calculators
cd electronics-calculators
git sparse-checkout set "/notebook-name1" "/notebook-name2"
```

Первая команда клонирует репозиторий без директорий. Последняя команда загружает требуемую(ые) директории блокнотов.

Запуск блокнотов возможен в специальной среде, ниже представлены варианты.

### Вариант I. Запуск на локальной машине Jupyter Desktop
<!-- TODO: добавит краткое описание и ссылку, начиная с установки Python локально Wiki. [Ссылка](https://github.com/jupyterlab/jupyterlab-desktop) -->

### Вариант II. Запуск на локальной машине в окружении venv
<!-- TODO: добавит краткое описание и ссылку Wiki. Вставить ссылку на установку Питон из Варината I -->

### Вариант III. Запуск на локальной машине в окружении Miniconda

1. Установите [Miniconda][1].

> [!TIP]
> _Anaconda/Miniconda_ предоставляет собой изолированные среды выполнения Python-приложений без виртуальных машин.

1. Войдите в терминал с окружением Conda и создайте окружение из файла зависимостей, затем выполните цепочку команд:

   ```bash
   conda env create --name electro-calcs --yes --file ./.devcontainer/environment.yml
   conda activate electro-calcs
   jupyter notebook
   ```

   (либо `jupyter lab`)

2. Если все правильно, автоматически откроется веб-браузер по-умолчанию с нужным URL. Eсли этого не произошло, в терминале будет ссылка с токеном, чтобы это сделать вручную.

См. подробную [документацию Wiki документация][3]

### Вариант IV. Запуск в Docker-контейнерах

1. Установите [Docker Desktop][2] (вместе с Docker Compose).

2. Из терминала в корневой директории проекта выполните:

   ```bash
   docker compose up
   ```

> [!TIP]
> Первый запуск может быть долгим, система автоматически начнет сборку контейнера `myjupyter/scipy-notebook`.

1. Откройте в браузере `http://localhost:8888/tree?token=...`. Токен доступа возьмите из логов
   контейнера.

См. подробную [документацию Wiki документация][3]

### Запуск удалённо (Dev Containers / GitHub Codespaces)

Проект содержит готовый `.devcontainer/devcontainer.json`.

**Dev Containers (VS Code):**

1. Установите расширение [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers).
2. Откройте папку проекта в VS Code.
3. Выполните команду **«Dev Containers: Reopen in Container»** — контейнер соберётся
   и настроится автоматически.

**GitHub Codespaces:**

1. Откройте репозиторий на GitHub.
2. Нажмите **Code** → **Codespaces** → создайте новое или подключитесь к
   существующему пространству.

См. подробную [документацию Wiki документация][3]

[1]: https://docs.conda.io/en/latest/ "Conda.io official page"
[2]: https://www.docker.com/products/docker-desktop/ "Docker"
[3]: https://github.com/Rustaphor/electronics-calculators/wiki "Документация Wiki"
[4]: https://jupyter.org/ "Jupyter Notebooks Official Page"
