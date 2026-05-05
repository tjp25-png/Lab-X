import unittest
from acc import Bank

class TestBank(unittest.TestCase):

    def test_calc_user_age(self):
        acc = Bank("2000-01-01")
        age = acc.calc_user_age()
        self.assertTrue(age >= 0)

    def test_get_creation_date(self):
        acc = Bank("2000-01-01")
        self.assertIsNotNone(acc.get_creation_date())

    def test_get_member_status(self):
        acc = Bank("2000-01-01")
        acc.deposit(1500)
        self.assertEqual(acc.get_member_status(), "Premium")

    def test_deposit(self):
        acc = Bank("2000-01-01")
        self.assertTrue(acc.deposit(100))
        self.assertEqual(acc.balance, 100)

    def test_withdrawal(self):
        acc = Bank("2000-01-01")
        acc.deposit(100)
        self.assertTrue(acc.withdraw(50))
        self.assertEqual(acc.balance, 50)


if __name__ == "__main__":
    unittest.main()