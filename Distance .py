# Delivery fee nikalne ka function
def calculate_delivery(distance, is_fragile):
    # Agar distance > 10 ya fragile ho to $15, warna $10
    return 15.00 if (distance > 10 or is_fragile == 'yes') else 10.00

while True:
    name = input("Name ('stop' to exit): ")
    if name.lower() == 'stop': 
        break
        
    weight = float(input("Weight (kg): "))
    distance = int(input("Distance (km): "))
    fragile = input("Fragile (yes/no): ").lower()
    
    # Bill calculate aur print karna
    fee = calculate_delivery(distance, fragile)
    print(f"\n--- Bill for {name} ---\nTotal Fee: ${fee:.2f}\n")
