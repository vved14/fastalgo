How to run:
## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install pytest
pytest

### 2) Add a quick sanity check command
In README:

```bash
python -c "from fastalgo.ds.union_find import UnionFind; print('ok')"
