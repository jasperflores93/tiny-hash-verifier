from hash_verifier.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_74f6e3():
    raw = [" delta ", "echo\n", "  ", "alpha"]
    assert process_data(raw) == ["delta", "echo", "alpha"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
