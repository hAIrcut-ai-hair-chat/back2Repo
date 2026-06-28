#!/usr/bin/env python3
import os
import sys
from pathlib import Path


def create_file(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.touch()


def create_files(entidade: str):
    print(f'Criando arquivos para: {entidade}')

    base_paths = [
        f'core/models/{entidade}.py',
        f'core/serializers/{entidade}.py',
        f'core/views/{entidade}.py',
    ]

    extra_files = [
        'core/models/__init__.py',
        'core/serializers/__init__.py',
        'core/views/__init__.py',
        'core/admin.py',
        'app/urls.py',
    ]

    all_files = base_paths + extra_files

    for file_path in all_files:
        create_file(Path(file_path))
        print(f'✔ Criado: {file_path}')

    print('Abrindo no VS Code...')

    # abre tudo no VS Code (melhor que os.system multi-linha)
    os.system(f"code {' '.join(all_files)}")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(f'Uso: python {sys.argv[0]} <entidade>')
        sys.exit(1)

    entidade = sys.argv[1].strip().lower()
    create_files(entidade)