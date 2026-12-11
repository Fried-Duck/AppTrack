from models import Application
from storage import save_applications


def test_save_creates_file(tmp_path):
    filename = tmp_path / "apps.csv"
    save_applications([Application("Acme", "Dev")], filename)
    assert filename.exists()