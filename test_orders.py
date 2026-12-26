
import unittest
from orders import lookup_order_status


class TestOrderStatus(unittest.TestCase):

    def test_existing_order(self):
        result = lookup_order_status("A123")
        self.assertEqual(result["status"], "Shipped")

    def test_delivered_order(self):
        result = lookup_order_status("C789")
        self.assertEqual(result["status"], "Delivered")

    def test_unknown_order(self):
        result = lookup_order_status("Z999")
        self.assertIn("error", result)


if __name__ == "__main__":
    unittest.main()
