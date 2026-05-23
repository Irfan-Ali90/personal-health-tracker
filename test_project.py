from unittest.mock import patch, mock_open, MagicMock
import datetime
from project import log_health_data, log_to_csv, view_progress, delete_recent_log, delete_whole_log, export_data, weekly_summary

# --- Constants ---
# Some constants to use in our tests, like fake dates and sample data
FAKE_DATE = '24-04-2026'
SAMPLE_DATA = [1000, 12000, 7]
test_data = [1000, 12000, 7]  # This is the expected result for our function
CSV_CONTENT = "DATE,CALORIES,STEPS,SLEEPHOURS\n24-04-2026,1000,12000,7\n23-04-2026,2000,8000,6\n"

# --- Helper ---
# This helper function will mock the current date whenever it's needed
def make_mock_datetime():
    mock_dt = MagicMock()
    mock_dt.now.return_value.strftime.return_value = FAKE_DATE  # Pretend it's always this date
    return mock_dt

# ── Function 1: log_health_data ──────────────────────────────────────────────

# This test simulates the user input to make sure the function returns the right result
def test_log_health_data():
    with patch('builtins.input', side_effect=['1000', '12000', '7']):  # Mock the user inputs for calories, steps, and hours of sleep
        result = log_health_data()  # Call the function
        assert result == test_data  # Check if the result matches the expected data

# Test for when the sleep input is invalid (e.g., over 24 hours)
def test_log_health_data_invalid_sleep():
    with patch('builtins.input', side_effect=['1000', '12000', '25']):  # Invalid sleep hours
        result = log_health_data()
        assert result is None  # Expecting None because the hours are invalid

# Test the function when parameters are directly passed (no user input needed)
def test_log_health_data_direct_params():
    result = log_health_data(calories=500, steps=8000, sleephours=6)  # Pass the values directly
    assert result == [500, 8000, 6]  # Ensure the result is exactly what we passed

# ── Function 2: log_to_csv ───────────────────────────────────────────────────

# Test that the CSV file writes headers only on the first run
def test_log_to_csv_writes_headers_on_first_run():
    m = mock_open()  # Mock the open function to simulate file writing
    # Mock datetime and file existence, and open the file for writing
    with patch('project.datetime.datetime', make_mock_datetime()), \
            patch('project.os.path.exists', return_value=False), \
            patch('builtins.open', m):
        log_to_csv(SAMPLE_DATA)  # Call the function to log the data

    # Check that the header was written to the file
    written = ''.join(c.args[0] for c in m().write.call_args_list)
    assert 'DATE' in written
    assert 'CALORIES' in written
    assert '1000' in written  # Ensure the data was written to the file

# Test for when the file already exists, headers should not be written again
def test_log_to_csv_no_headers_if_file_exists():
    m = mock_open()
    with patch('project.datetime.datetime', make_mock_datetime()), \
            patch('project.os.path.exists', return_value=True), \
            patch('builtins.open', m):
        log_to_csv(SAMPLE_DATA)

    written = ''.join(c.args[0] for c in m().write.call_args_list)
    assert 'DATE' not in written  # No headers should be written again
    assert 'CALORIES' not in written

# ── Function 3: view_progress ────────────────────────────────────────────────

# This test checks if the function can correctly display progress when data is available
def test_view_progress_with_data(capsys):
    with patch('builtins.open', mock_open(read_data=CSV_CONTENT)):
        view_progress()  # Call the function to show progress

    # Capture and verify the output
    output = capsys.readouterr().out
    assert "Total Calories: 3000" in output
    assert "Average Steps per Day: 10000.00" in output
    assert "Average Sleep Hours per Day: 6.50" in output

# This test checks if the function handles the case when no data file is found
def test_view_progress_file_not_found(capsys):
    with patch('builtins.open', side_effect=FileNotFoundError):
        view_progress()

    output = capsys.readouterr().out
    assert "No data file found" in output  # Expect this message when the file doesn't exist

# ── Function 4: delete_recent_log ────────────────────────────────────────────

# This test ensures that the most recent log entry is deleted from the file
def test_delete_recent_log_removes_last_row(capsys):
    m = mock_open(read_data=CSV_CONTENT)
    m.return_value.__iter__ = lambda self: iter(CSV_CONTENT.splitlines(keepends=True))  # Simulate reading lines

    with patch('builtins.open', m), patch('time.sleep'):  # Mock sleep to speed up tests
        delete_recent_log()  # Call the function

    output = capsys.readouterr().out
    assert "most recent log entry has been deleted" in output  # Check that the deletion message is shown

    # Ensure that the last row (24-04-2026) is removed and 23-04-2026 remains
    written = ''.join(c.args[0] for c in m().write.call_args_list)
    assert '23-04-2026' not in written  # last row removed ✓
    assert '24-04-2026' in written      # earlier row kept ✓

# ── Function 5: delete_whole_log ────────────────────────────────────────────

# This test checks if the whole log is deleted and only the header remains
def test_delete_whole_log(capsys):
    m = mock_open()
    with patch('builtins.open', m), patch('time.sleep'):
        delete_whole_log()  # Call the function

    output = capsys.readouterr().out
    assert "All logs have been successfully deleted" in output

    # Only the header row should be written
    written = ''.join(c.args[0] for c in m().write.call_args_list)
    assert 'DATE' in written
    assert 'CALORIES' in written

# ── Function 6: export_data ────────────────────────────────────────────

# This test checks if the export function is working correctly
def test_export_data(capsys):
    m = mock_open(read_data=CSV_CONTENT)
    with patch('builtins.open', m), patch('time.sleep'):
        export_data()  # Call the function to export data

    output = capsys.readouterr().out
    assert "successfully exported to 'export.csv'" in output

    # Verify that the correct data was written to the export file
    written = str(m().writelines.call_args)
    assert 'CALORIES' in written
    assert '24-04-2026' in written

# ── Function 7: weekly_summary ────────────────────────────────────────────

# This test checks if the weekly summary is correctly calculated
def test_weekly_summary(capsys):
    fake_now = datetime.datetime(2026, 4, 24)
    m = mock_open(read_data=CSV_CONTENT)
    m.return_value.__iter__ = lambda self: iter(CSV_CONTENT.splitlines(keepends=True))

    mock_now = MagicMock()
    mock_now.strftime.side_effect = lambda fmt: fake_now.strftime(fmt)
    mock_now.__sub__ = lambda self, other: fake_now - other  # support timedelta subtraction

    with patch('project.datetime.datetime') as mock_dt, \
            patch('builtins.open', m), \
            patch('time.sleep'):

        mock_dt.now.return_value = mock_now
        mock_dt.timedelta = datetime.timedelta

        weekly_summary()  # Call the function to generate the summary

    output = capsys.readouterr().out
    assert "Total Steps: 20000" in output
    assert "Total Calories: 3000" in output
    assert "Total Sleep Hours: 13.0" in output
