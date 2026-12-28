"""Exercise contract code in memory. Consensus readings are explicit fixtures."""
import json
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch

vm = SimpleNamespace(Contract=object, vm=SimpleNamespace(UserError=ValueError),
                     public=SimpleNamespace(view=lambda f: f, write=lambda f: f),
                     message=SimpleNamespace(sender_address="alice"),
                     eq_principle=SimpleNamespace(strict_eq=lambda fn: fn()),
                     nondet=SimpleNamespace(exec_prompt=lambda prompt: "{}"))
with patch.dict(sys.modules, genlayer=SimpleNamespace(gl=vm, TreeMap=dict)):
    from contracts import main


class Rules(unittest.TestCase):
    def setUp(self):
        vm.message.sender_address = "alice"
        self.c = main.Keybalance()
        self.c.records = {}
        self.key = "alice/1"

    def state(self):
        return json.loads(self.c.inspect_record(self.key))

    def test_unanchored_output(self):
        with patch.object(vm.nondet, "exec_prompt", return_value='{"quote":"fabricated"}'):
            with self.assertRaises(ValueError):
                main.read_facts("policy", {}, "original content", {})

    def test_balance_and_freeze(self):
        self.c.design(1, "Easy lookup")
        with patch.object(main, "read_facts", side_effect=[
                ("DIRECT","NEW"), ("DIRECT","COPY"), ("REVERSE","NEW")]):
            self.c.item(self.key, 0, "easy")
            with self.assertRaises(ValueError):
                self.c.seal(self.key, 1)
            with self.assertRaises(ValueError):
                self.c.item(self.key, 1, "also easy")
            self.c.item(self.key, 1, "difficult")
        self.c.seal(self.key, 2)
        with self.assertRaises(ValueError):
            self.c.item(self.key, 2, "late")
        self.c.respond(self.key, "51")
        with self.assertRaises(ValueError):
            self.c.respond(self.key, "15")
        vm.message.sender_address = "bob"
        self.c.respond(self.key, "24")
        self.assertEqual(self.state()["bins"], {"10":1, "4":1})
        self.assertEqual(self.state()["sum"], 14)

    def test_all_pairs(self):
        for a in range(1,6):
            for b in range(1,6):
                items = [["a","DIRECT"],["b","REVERSE"]]
                self.assertEqual(main.score(items, str(a)+str(b)), a+6-b)

    def test_bad_digits(self):
        for value in ["1","00","36","aa","113"]:
            with self.assertRaises(ValueError):
                main.score([["a","DIRECT"],["b","REVERSE"]], value)
