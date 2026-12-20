from datetime import date

import pytest

from EZTrack.models import Application
from EZTrack.export import load_applications, save_applications


def test_save_creates_file(tmp_path):
    filename = tmp_path / "apps.csv"
    save_applications([Application("Acme", "Dev")], filename)
    assert filename.exists()


# Round trip: what we save should be what we get back
def test_save_then_load_keeps_data(tmp_path):
    filename = tmp_path / "apps.csv"
    original = [
        Application("Acme", "Dev", status="Applied",
                    date_applied=date(2026, 1, 5), deadline=date(2026, 2, 1),
                    notes="call Bob, then email"),
        Application("Joe's", "Runner"),
    ]

    save_applications(original, filename)
    loaded = load_applications(filename)

    assert len(loaded) == 2
    # to_dict() holds every saved field, so this compares all of them at once
    for before, after in zip(original, loaded):
        assert after.to_dict() == before.to_dict()


# Before anything has been saved there is no file, so we expect an empty list
def test_load_missing_file_returns_empty_list(tmp_path):
    assert load_applications(tmp_path / "nope.csv") == []


# Saving into a folder that doesn't exist fails with an OSError,
# which is what the menu catches
def test_save_into_missing_folder_raises_oserror(tmp_path):
    with pytest.raises(OSError):
        save_applications([], tmp_path / "missing" / "jobs.csv")
