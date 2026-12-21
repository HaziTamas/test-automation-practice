import pytest

from logtools import (
    check_voltage,
    count_errors,
    count_levels,
    parse_voltage,
    write_report,
)


def test_count_errors_bench_log():
    assert count_errors("bench.log") == 3


def test_count_errors_nope_log():
    assert count_errors("nope.log") is None


@pytest.mark.parametrize(
    "text, expected",
    [
        pytest.param("11.2V", 11.2, id="float"),
        pytest.param("12V", 12.0, id="int"),
        pytest.param("abcV", None, id="invalid_returns_none"),
        pytest.param(" 12.5V ", 12.5, id="whitespace"),
        pytest.param("12.5v", 12.5, id="lowercase_v"),
        pytest.param("12.5v\n", 12.5, id="strips_newline"),
    ],
)
def test_parse_voltage(text, expected):
    assert parse_voltage(text) == expected


def test_count_levels_lines():
    lines = [
        "2026-12-11 08:00:01 INFO a",
        "2026-12-11 08:00:02 ERROR b",
        "2026-12-11 08:00:03 ERROR d",
        "2026-12-11 08:00:04 INFO e",
    ]
    assert count_levels(lines) == {"INFO": 2, "ERROR": 2}


# Partitions: v < 0 (raises) | 0 <= v < 11.5 (LOW) | 11.5..14.5 (OK) | v > 14.5 (HIGH)
# Boundaries tested on both sides with step 0.1: 0, 11.5, 14.5
def test_check_voltage_negative_raises():
    with pytest.raises(ValueError, match="negative"):
        check_voltage(-0.1)


@pytest.mark.parametrize(
    "v, expected",
    [
        pytest.param(0, "LOW", id="zero_boundary"),
        pytest.param(11.4, "LOW", id="low"),
        pytest.param(11.5, "OK", id="low_limit"),
        pytest.param(13, "OK", id="normal"),
        pytest.param(14.5, "OK", id="high_limit"),
        pytest.param(14.6, "HIGH", id="high"),
    ],
)
def test_check_voltage(v, expected):
    assert check_voltage(v) == expected


@pytest.mark.parametrize(
    "content, expected",
    [
        pytest.param("INFO a\nERROR b\nERROR c\n", 2, id="two_errors"),
        pytest.param("INFO a\nINFO b\nWARNING c\n", 0, id="no_error"),
        pytest.param("", 0, id="empty_file"),
    ],
)
def test_count_errors(tmp_path, content, expected):
    log = tmp_path / "test.log"  # path inside a fresh temp folder
    log.write_text(content)  # create the file with this content
    assert count_errors(log) == expected


@pytest.fixture
def sample_log(tmp_path):
    log = tmp_path / "sample.log"
    log.write_text("INFO a\nERROR b\nWARNING c\nERROR d\n")
    return log


def test_write_report(sample_log, tmp_path):
    report_path = tmp_path / "report.txt"  # output location
    write_report(sample_log, report_path)  # read sample.log, write report.txt
    assert (
        report_path.read_text() == "Bench report\nTotal Lines: 4\nErrors: 2\n"
    )  # what should report.txt contain?
