from pathlib import Path
import re
import unittest


PAGE = Path(__file__).parents[1] / "docs" / "portal" / "index.html"


class PublicPortalTests(unittest.TestCase):
    def test_page_is_self_contained_and_discloses_limits(self):
        html = PAGE.read_text(encoding="utf-8")
        self.assertIn("Проверка выполняется в браузере", html)
        self.assertIn("не shell-парсер и не песочница", html)
        self.assertIn("не отправляется на сервер", html)
        self.assertNotRegex(html, re.compile(r"<form[^>]+action=", re.I))
        self.assertNotRegex(html, re.compile(r"<script[^>]+src=", re.I))

    def test_known_risk_patterns_are_present(self):
        html = PAGE.read_text(encoding="utf-8")
        for marker in ("Удаление файлов", "Повышение привилегий", "Опасная операция Git",
                       "Удаление контейнеров", "Удаление ресурсов кластера",
                       "Разрушительная SQL-операция", "approve-production-workspace", "default-deny: no policy rule matched"):
            with self.subTest(marker=marker):
                self.assertIn(marker, html)


if __name__ == "__main__":
    unittest.main()
