# Git 忽略配置说明 (.gitignore)

此文件定义了 Git 应该忽略的文件和目录，以避免将临时文件、环境配置或敏感数据提交到代码仓库。

## 主要忽略内容：

- **Python 临时文件**: `__pycache__`, `*.pyc`, `*.pyo` 等。
- **构建和分发目录**: `build/`, `dist/`, `*.egg-info/`。
- **虚拟环境**: `.env`, `.venv`, `venv/`, `env/`。
- **IDE 配置**: `.vscode/`, `.idea/`。
- **日志文件**: `*.log`, `pip-log.txt`。
- **缓存目录**: `.pytest_cache/`, `.mypy_cache/`。
- **本项目特定**:
    - `1688_products/`: 抓取的商品数据存放目录。
    - `downloads/`: 下载的临时文件目录。

## 建议
请勿删除原始的 `.gitignore` 文件，它是确保仓库整洁的关键。
