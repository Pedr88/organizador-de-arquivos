import tempfile
import unittest
from pathlib import Path

from main import organize_files


class OrganizerTests(unittest.TestCase):
    def test_classifies_multiple_extensions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "photo.JPG").write_text("image")
            (root / "archive.tar.gz").write_text("archive")
            (root / "unknown").write_text("other")
            self.assertEqual(organize_files(directory), (3, 3))
            self.assertEqual((root / "images" / "photo.JPG").read_text(), "image")
            self.assertEqual((root / "compressed_files" / "archive.tar.gz").read_text(), "archive")
            self.assertEqual((root / "others" / "unknown").read_text(), "other")

    def test_collision_preserves_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "documents").mkdir()
            (root / "notes.txt").write_text("new")
            (root / "documents" / "notes.txt").write_text("old")
            self.assertEqual(organize_files(directory), (0, 0))
            self.assertEqual((root / "notes.txt").read_text(), "new")
            self.assertEqual((root / "documents" / "notes.txt").read_text(), "old")

    def test_dry_run_does_not_move_or_create(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("a.txt", "b.txt"):
                (root / name).write_text(name)
            self.assertEqual(organize_files(directory, dry_run=True), (2, 1))
            self.assertEqual({file.name for file in root.iterdir()}, {"a.txt", "b.txt"})

    def test_file_as_destination_is_skipped(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "documents").write_text("not a directory")
            (root / "notes.txt").write_text("notes")
            self.assertEqual(organize_files(directory), (0, 0))
            self.assertEqual((root / "notes.txt").read_text(), "notes")
            self.assertEqual((root / "documents").read_text(), "not a directory")

    def test_skips_hidden_and_subdirectories(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".hidden.txt").write_text("hidden")
            (root / "subdir").mkdir()
            (root / "subdir" / "inner.txt").write_text("inner")
            self.assertEqual(organize_files(directory), (0, 0))
            self.assertTrue((root / ".hidden.txt").exists())
            self.assertTrue((root / "subdir" / "inner.txt").exists())


if __name__ == "__main__":
    unittest.main()
