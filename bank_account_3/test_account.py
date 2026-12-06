import unittest

from account import Account, InsufficientFundsError


class AccountTests(unittest.TestCase):
    def setUp(self):
        self.account = Account("Ali", 100)

    def test_deposit(self):
        self.account.deposit(50)
        self.assertEqual(self.account.balance, 150)

    def test_withdraw(self):
        self.account.withdraw(30)
        self.assertEqual(self.account.balance, 70)

    def test_withdraw_too_much(self):
        with self.assertRaises(InsufficientFundsError):
            self.account.withdraw(500)


if __name__ == "__main__":
    unittest.main()
