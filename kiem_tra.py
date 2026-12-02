import unittest

from li_xi import route_count


class RouteCountTests(unittest.TestCase):
    def test_base_cases_and_invalid_input(self):
        self.assertEqual(route_count(0), 1)
        self.assertEqual(route_count(1), 1)
        self.assertEqual(route_count(-3), 0)

    def test_small_route_counts(self):
        expected = {2: 2, 3: 3, 4: 5, 5: 8, 10: 89}
        for cells, count in expected.items():
            with self.subTest(cells=cells):
                self.assertEqual(route_count(cells), count)

    def test_large_route_counts(self):
        self.assertEqual(route_count(40), 165580141)
        self.assertEqual(route_count(80), 37889062373143906)

    def test_result_is_an_integer(self):
        self.assertIs(type(route_count(80)), int)


if __name__ == "__main__":
    unittest.main()
