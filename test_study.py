import unittest
from study import experiment


class TestStudy(unittest.TestCase):
    def test_experiment(self):
        a = experiment()
        self.assertEqual(sum(a['users']), 40000)
        self.assertLess(a['interval'][0], a['lift'])
        self.assertGreater(a['interval'][1], a['lift'])
        self.assertEqual(a['decision'] == 'Roll out', a['interval'][0] > 0.006 and a['split_p'] >= 0.01)

    def test_reproducibility(self):
        self.assertEqual(experiment(), experiment())
        self.assertNotEqual(experiment(), experiment(1701))
