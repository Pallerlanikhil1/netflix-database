import unittest

from catalog_demo import demo_database, reports


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.db = demo_database()
        self.addCleanup(self.db.close)
        self.queries = list(reports())

    def rows(self, heading_fragment):
        query, = [sql for title, sql in self.queries if heading_fragment in title]
        return self.db.execute(query).fetchall()

    def test_full_catalog(self):
        self.assertGreaterEqual(len(self.queries), 22)
        for heading, sql in self.queries:
            with self.subTest(report=heading):
                self.assertTrue(heading)
                self.db.execute(sql).fetchall()

    def test_null_scores_excluded_from_both_rankings(self):
        for heading in ("top 10 shows", "bottom 10 shows"):
            self.assertEqual(self.rows(heading), [("Northbound", "SHOW", 8.7)])

    def test_remakes_keep_separate_season_counts(self):
        self.db.execute("""INSERT INTO titles (id, title, type, seasons)
                           VALUES ('remake', 'Northbound', 'SHOW', 5)""")
        self.assertEqual(self.rows("most seasons")[:2], [
            ("remake", "Northbound", 5), ("demo-s1", "Northbound", 3)
        ])

    def test_multiple_roles_count_as_one_title(self):
        self.db.execute("INSERT INTO credits VALUES ('demo-m1','Avery Park','Sam','ACTOR')")
        self.assertEqual(dict(self.rows("top 20 actors"))["Avery Park"], 2)
        self.assertEqual(dict(self.rows("most highly rated"))["Avery Park"], 2)

    def test_recurring_roles_need_known_character_and_distinct_ids(self):
        self.db.execute("UPDATE titles SET title = 'Same name'")
        for name in (None, "  "):
            self.db.executemany("INSERT INTO credits VALUES (?, 'Casey', ?, 'ACTRESS')",
                                [("demo-m1", name), ("demo-m2", name)])
        self.assertEqual(self.rows("same character"), [("Avery Park", "Morgan", 2)])
