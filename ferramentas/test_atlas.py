import unittest
from atlas import compare, normalize, query_plan

class AtlasTests(unittest.TestCase):
    def test_diacritics(self):
        self.assertEqual(normalize("ŁÓDŹ"), "lodz")
    def test_missing_is_not_conflict(self):
        result = compare({"nome":"João Silva"}, {"nome":"Joao Silva"})
        self.assertIn("pai", result["ausentes"])
        self.assertFalse(result["divergencias"])
    def test_conflict_not_identity(self):
        result = compare({"nome":"Jan Kowalski","pai":"Piotr","ano":"1820"},
                         {"nome":"Jan Kowalski","pai":"Adam","ano":"1850"})
        self.assertEqual(len(result["divergencias"]),2)
        self.assertEqual(result["status"],"revisao_manual")
    def test_queries(self):
        self.assertEqual(len(query_plan("Jan",["Jan","Joannes"],"Lviv","1900")),2)

if __name__ == "__main__":
    unittest.main()
