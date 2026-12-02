import io
import sqlite3
import tempfile
import unittest
from contextlib import closing, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from main import dialog
from store import MODEL, SCHEMA, build, search
from tools import run_agent


class AgentTests(unittest.TestCase):
    def test_sql_and_search(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "knowledge_base.db"
            with closing(sqlite3.connect(path)) as db, db:
                db.execute(SCHEMA)
                db.execute("INSERT INTO chunks(source,content,embedding,model) VALUES (?,?,?,?)",
                           ("demo#1", "Учебная запись", "[0.1, 0.2]", "demo"))
                db.execute("UPDATE chunks SET content=? WHERE source=?", ("Правка", "demo#1"))
                self.assertEqual(db.execute("SELECT content FROM chunks").fetchone()[0], "Правка")
                db.execute("DELETE FROM chunks WHERE source=?", ("demo#1",))
                self.assertEqual(db.execute("SELECT COUNT(*) FROM chunks").fetchone()[0], 0)
            self.assertEqual(build(path), 6)
            self.assertEqual(build(path), 6)
            for question in ("В каком году Казанский Кремль включён в список ЮНЕСКО?",
                             "Когда Казанский Кремль внесли в перечень ЮНЕСКО?"):
                self.assertTrue(any("2000" in text for _, _, text in search(question, db_path=path)))
            self.assertEqual(search("квазикристалл нейтрино", db_path=path), [])
            with closing(sqlite3.connect(path)) as db:
                self.assertEqual(db.execute("SELECT DISTINCT model FROM chunks").fetchall(), [(MODEL,)])

    @patch("tools.ask", return_value='{"tool":"trip_balance","budget":10000,"spent":3500}')
    def test_budget_and_sign(self, router):
        result = run_agent(None, "Бюджет поездки 10000, траты 3500")
        self.assertIn("6500.00", result[1])
        with self.assertRaises(ValueError):
            run_agent(None, "Бюджет поездки 10000, траты -3500")

    @patch("main.run_agent", side_effect=[RuntimeError("test"), ("search", "Ответ", ["test#1"])])
    def test_empty_input_and_recovery(self, agent):
        with patch("builtins.input", side_effect=["", "сбой", "повтор", "выход"]),                 redirect_stdout(io.StringIO()), self.assertLogs(level="ERROR"):
            self.assertEqual(dialog(None), [("повтор", "Ответ")])
        self.assertEqual(agent.call_count, 2)


if __name__ == "__main__":
    unittest.main()
