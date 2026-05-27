import unittest
from inventory import process_inventory_order

class TestInventoryProcessing(unittest.TestCase):

    def test_basic_functionality(self):
        requested_items = [
            {'id': 'item1', 'price': 10},
            {'id': 'item2', 'price': 20},
            {'id': 'item3', 'price': 30}
        ]

        inventory = [
            {'id': 'item1', 'quantity': 5},
            {'id': 'item2', 'quantity': 3},
            {'id': 'item3', 'quantity': 1}
        ]

        quantity_requested = 2

        result = process_inventory_order(
            requested_items,
            inventory,
            quantity_requested
        )

        self.assertEqual(len(result['successful_items']), 2)
        self.assertEqual(result['total_cost'], 60)

        self.assertEqual(inventory[0]['quantity'], 3)
        self.assertEqual(inventory[1]['quantity'], 1)
        self.assertEqual(inventory[2]['quantity'], 1)

    def test_insufficient_quantity(self):
        requested_items = [
            {'id': 'item1', 'price': 10}
        ]

        inventory = [
            {'id': 'item1', 'quantity': 1}
        ]

        quantity_requested = 2

        result = process_inventory_order(
            requested_items,
            inventory,
            quantity_requested
        )

        self.assertEqual(len(result['successful_items']), 0)
        self.assertEqual(result['total_cost'], 0)

    def test_item_not_found(self):
        requested_items = [
            {'id': 'item1', 'price': 10},
            {'id': 'item_nonexistent', 'price': 20}
        ]

        inventory = [
            {'id': 'item1', 'quantity': 5}
        ]

        quantity_requested = 1

        result = process_inventory_order(
            requested_items,
            inventory,
            quantity_requested
        )

        self.assertEqual(len(result['successful_items']), 1)
        self.assertEqual(result['total_cost'], 10)


if __name__ == "__main__":
    unittest.main()