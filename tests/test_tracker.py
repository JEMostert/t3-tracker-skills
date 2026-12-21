import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TRACKER = Path(__file__).resolve().parents[1] / "skills/agents/tracker"


class Tracker(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.board = Path(tmp.name) / "index.html"

    def run_board(self, *args, error=False):
        result = subprocess.run([sys.executable, TRACKER / "board.py", self.board, *args],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, not error, result.stderr)
        return result.stdout

    def test_existing_board_keeps_settings_and_foreign_files_survive(self):
        self.board.write_text("personal site")
        self.run_board("init", "personal", error=True)
        self.assertEqual(self.board.read_text(), "personal site")
        html = (TRACKER / "assets/board.html").read_text()
        self.board.write_text(html.replace('"tasks": []', '"tasks": [], "sections": ["tasks"], "custom": 9'))
        self.run_board("init", "personal")
        task = json.loads(self.run_board("start", "tabs", "Explore </script>"))
        from datetime import datetime
        self.assertEqual((datetime.fromisoformat(task["deadline"]) -
                          datetime.fromisoformat(task["updated"])).total_seconds(), 1800)
        self.assertIn('"custom": 9', self.board.read_text())
        self.assertIn('"sections"', self.board.read_text())
        self.assertNotIn("Explore </script>", self.board.read_text())
        self.run_board("start", "tabs", "again", error=True)
        self.run_board("start", "notes", "other project")
        self.run_board("hide", "tabs", error=True)
        self.run_board("report", "tabs", task["id"], '{"state":"done"}', error=True)
        self.run_board("finish", "tabs", task["id"], "preview ready")
        self.run_board("start", "tabs", "again", error=True)
        self.run_board("review", "tabs", task["id"], "keep")
        self.run_board("start", "tabs", "again")
        self.run_board("finish", "tabs", task["id"], "late callback", error=True)

    def test_work_and_missed_checkpoints(self):
        self.run_board("init", "work")
        self.run_board("start", "lab", "experiment", error=True)
        self.run_board("init", "personal", error=True)
        self.run_board("report", "lab", "issue1", json.dumps(dict(
            state="building", checkpoint="2020-01-01T10:00:00Z", branch="fix/test")))
        self.assertIn("issue1", self.run_board("due"))
        self.run_board("report", "lab", "issue1", '{"state":"done"}')
        self.assertNotIn("issue1", self.run_board("due"))
        self.run_board("hide", "lab")
        self.assertIn("fix/test", self.board.read_text())
        self.run_board("restore", "lab")

    def test_installed_link_cannot_overwrite_the_shared_template(self):
        import shutil
        copy = self.board.parent / "tracker"
        shutil.copytree(TRACKER, copy)
        link = self.board.parent / "installed"
        link.symlink_to(copy)
        template = link / "assets/board.html"
        before = template.read_bytes()
        result = subprocess.run([sys.executable, link / "board.py", template, "init", "work"],
                                capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(template.read_bytes(), before)
