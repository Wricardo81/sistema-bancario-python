import contextlib
import importlib.util
import io
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

SOURCE = (
    ROOT
    / "sistema-bancario-python"
    / "sistema-bancario-python"
    / "banco.py"
)

spec = importlib.util.spec_from_file_location(
    "banco", SOURCE
)

banco = importlib.util.module_from_spec(spec)
spec.loader.exec_module(banco)


class BankingTests(unittest.TestCase):

    def setUp(self):
        self.output = io.StringIO()
        self.redirect = contextlib.redirect_stdout(
            self.output
        )
        self.redirect.__enter__()
        self.addCleanup(
            self.redirect.__exit__, None, None, None
        )

    def withdraw(self, **overrides):
        params = {
            "saldo": 1000.0,
            "valor": 100.0,
            "extrato": "",
            "limite": 500.0,
            "numero_saques": 0,
            "limite_saques": 3,
        }
        params.update(overrides)
        return banco.sacar(**params)

    def test_positive_deposit(self):
        saldo, extrato = banco.depositar(
            100.0, 50.0, ""
        )
        self.assertEqual(saldo, 150.0)
        self.assertTrue(extrato)

    def test_zero_deposit_rejected(self):
        self.assertEqual(
            banco.depositar(100.0, 0.0, "original"),
            (100.0, "original"),
        )

    def test_negative_deposit_rejected(self):
        self.assertEqual(
            banco.depositar(100.0, -50.0, "original"),
            (100.0, "original"),
        )

    def test_deposit_preserves_previous_statement(self):
        saldo, extrato = banco.depositar(
            100.0, 25.0, "previous\n"
        )
        self.assertEqual(saldo, 125.0)
        self.assertTrue(extrato.startswith("previous\n"))
        self.assertGreater(len(extrato), len("previous\n"))

    def test_valid_withdrawal(self):
        saldo, extrato, count = self.withdraw()
        self.assertEqual(saldo, 900.0)
        self.assertEqual(count, 1)
        self.assertTrue(extrato)

    def test_insufficient_balance(self):
        self.assertEqual(
            self.withdraw(saldo=50.0),
            (50.0, "", 0),
        )

    def test_withdrawal_limit(self):
        self.assertEqual(
            self.withdraw(valor=501.0),
            (1000.0, "", 0),
        )

    def test_daily_withdrawal_count_limit(self):
        self.assertEqual(
            self.withdraw(numero_saques=3),
            (1000.0, "", 3),
        )

    def test_zero_withdrawal_rejected(self):
        self.assertEqual(
            self.withdraw(valor=0.0),
            (1000.0, "", 0),
        )

    def test_negative_withdrawal_rejected(self):
        self.assertEqual(
            self.withdraw(valor=-100.0),
            (1000.0, "", 0),
        )

    def test_withdrawal_at_exact_limit(self):
        saldo, extrato, count = self.withdraw(
            valor=500.0
        )
        self.assertEqual(saldo, 500.0)
        self.assertEqual(count, 1)
        self.assertTrue(extrato)

    def test_withdrawal_of_full_balance(self):
        saldo, extrato, count = self.withdraw(
            saldo=100.0,
            valor=100.0,
        )
        self.assertEqual(saldo, 0.0)
        self.assertEqual(count, 1)

    def test_find_existing_user(self):
        user = {"cpf": "test-user"}
        self.assertEqual(
            banco.filtrar_usuario("test-user", [user]),
            user,
        )

    def test_find_missing_user(self):
        self.assertIsNone(
            banco.filtrar_usuario("missing-user", [])
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
