import csv
import io
from upgrade import table_to_csv, write_csv_file


def test_table_to_csv_basic():
    out = table_to_csv(["a", "b"], [[1, 2], [3, 4]])
    r = list(csv.reader(io.StringIO(out)))
    assert r == [["a", "b"], ["1", "2"], ["3", "4"]]


def test_empty_rows():
    out = table_to_csv(["x"], [])
    assert out.strip() == "x"


def test_write_csv_file(tmp_path):
    p = tmp_path / "out.csv"
    n = write_csv_file(str(p), ["h"], [[1], [2]])
    assert n == 2
    assert p.read_text().strip().count("\n") == 2
