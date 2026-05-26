def order_summary(item, price, quantity=1, **extras):
    total = price * quantity
    
    print("Order Summary:")
    print(f"Item: {item}")
    print(f"Unit Price: ${price}")
    print(f"Quantity: {quantity}")
    
    if extras:  # if there are any extras
        print("Extras:")
        for key, value in extras.items():
            print(f"  {key}: {value}")
    
    print(f"Total Cost: ${total:.2f}")
    return total


# Test the function
order_summary("Pizza", 8.5, 2, size="Large", topping="Mushrooms")
