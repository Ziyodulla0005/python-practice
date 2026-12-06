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

    def test_transfer(self):
        other = Account("Vali")
        self.account.transfer(other, 40)
        self.assertEqual(self.account.balance, 60)
        self.assertEqual(other.balance, 40)

    def test_history(self):
        self.account.deposit(10)
        self.account.withdraw(5)
        self.assertEqual(self.account.history, [("deposit", 10), ("withdraw", 5)])

    def test_statement(self):
        self.account.deposit(10)
        self.assertEqual(self.account.statement(), ["deposit: 10"])


if __name__ == "__main__":
    unittest.main()
