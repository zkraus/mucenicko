# mucenicko
miscellaneous practice files


## installation

```shell
python -m venv .venv
source .venv
pip install -r requirements.txt
```

Reactivate virtual env in the next session
```shell
source .venv
```

## Running exercises

Please do use pytest by default

```shell
pytest tests/s01/test_e01.py
```

for all available tests
```shell
pytest
```

Otherwise, running scripts directly

```shell
python s01/e01_terrible_function.py
```
Please note: not all exercises might not have proper main function

## project structure

* **s01/** -- the Season 01 of the extersizes <-- YOU BEGIN HERE
* **tests/** -- recommended directory for writing tests using pytest conventions