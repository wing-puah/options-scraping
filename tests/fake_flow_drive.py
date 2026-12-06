"""An in-memory stand-in for the slice of DriveClient the flow chain uses.

compile_flow, gc_flow and check_pipeline all walk date folders, list a date's
snapshots, and download / upload / trash by file id. A MagicMock can answer one
of those at a time; the stale-snapshot tests need them to AGREE with each other
(what compile uploads is what the next date's lookup finds), so this keeps real
state instead: `{date: {filename: csv_text}}`.

File ids are `"<date>/<filename>"`, and a date's folder id is the date itself.
"""
from pathlib import Path

from lib.drive_client import snapshot_files

HEADER = "Symbol,Type,Strike,Expires,Trade,Size,Side,Premium,Time,Volume\n"


def flow_csv(*trades: tuple[str, str]) -> str:
    """A flow CSV with one row per `(symbol, time)`; every other column is fixed.

    Symbol and Time are both in the trade identity, so two calls that share a
    pair describe the SAME trade and two that differ describe different ones.
    """
    return HEADER + "".join(
        f"{sym},Call,100,2026-12-18,2.50,10,ask,1000,{time} ET,100\n" for sym, time in trades)


class FakeFlowDrive:
    def __init__(self, folders: dict[str, dict[str, str]]):
        self.folders = {d: dict(files) for d, files in folders.items()}
        self.trashed: list[str] = []

    # ── folders ──
    def list_date_folders(self) -> dict[str, str]:
        return {d: d for d in self.folders}

    def find_date_folder(self, date_str: str) -> str | None:
        return date_str if date_str in self.folders else None

    def get_or_create_date_folder(self, date_str: str) -> str:
        self.folders.setdefault(date_str, {})
        return date_str

    # ── files ──
    def file_exists(self, name: str, folder_id: str) -> str | None:
        return f"{folder_id}/{name}" if name in self.folders.get(folder_id, {}) else None

    def list_files_for_date(self, prefix: str, date_str: str) -> list[dict]:
        files = [{"id": f"{date_str}/{n}", "name": n} for n in self.folders.get(date_str, {})]
        return snapshot_files(files, prefix, date_str)

    def list_files(self, prefix: str) -> list[dict]:
        return [{"id": f"{d}/{n}", "name": n}
                for d, files in self.folders.items() for n in files
                if n.startswith(f"{prefix}-")]

    def download(self, file_id: str, name: str | None = None) -> str:
        date_str, filename = file_id.split("/", 1)
        return self.folders[date_str][filename]

    def upload(self, local_path, name: str, folder_id: str, **_kwargs) -> str:
        self.folders[folder_id][name] = Path(local_path).read_text()
        return f"{folder_id}/{name}"

    def trash(self, file_id: str) -> None:
        date_str, filename = file_id.split("/", 1)
        del self.folders[date_str][filename]
        self.trashed.append(filename)
