def process_inventory_order(requested_items, inventory, quantity_requested):
    successful_items = []
    total_cost = 0

    for requested_item in requested_items:
        item_found = False

        for inventory_item in inventory:
            if requested_item['id'] == inventory_item['id']:
                item_found = True

                if inventory_item['quantity'] >= quantity_requested:
                    successful_items.append(requested_item)

                    total_cost += (
                        requested_item['price'] * quantity_requested
                    )

                    inventory_item['quantity'] -= quantity_requested

                break

        if not item_found:
            print(f"Item {requested_item['id']} not available")

    return {
        'successful_items': successful_items,
        'total_cost': total_cost
    }