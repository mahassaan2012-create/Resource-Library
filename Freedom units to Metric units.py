def freedom_to_metric():
    print("--- Freedom Units to Metric Converter ---")
    print("1. Fahrenheit (°F) to Celsius (°C)")
    print("2. Miles (mi) to Kilometers (km)")
    print("3. Feet (ft) to Meters (m)")
    print("4. Inches (in) to Centimeters (cm)")
    print("5. Pounds (lbs) to Kilograms (kg)")
    print("6. Gallons (gal) to Liters (L)")
    
    choice = input("\nChoose a conversion (1-6): ")
    
    # 1. Temperature
    if choice == '1':
        f = float(input("Enter Fahrenheit: "))
        c = (f - 32) * 5/9
        print(f"📐 {f}°F = {c:.2f}°C")
        
    # 2. Long Distance
    elif choice == '2':
        miles = float(input("Enter miles: "))
        km = miles * 1.60934
        print(f"📐 {miles} mi = {km:.2f} km")
        
    # 3. Medium Distance
    elif choice == '3':
        feet = float(input("Enter feet: "))
        meters = feet * 0.3048
        print(f"📐 {feet} ft = {meters:.2f} m")
        
    # 4. Short Distance
    elif choice == '4':
        inches = float(input("Enter inches: "))
        cm = inches * 2.54
        print(f"📐 {inches} in = {cm:.2f} cm")
        
    # 5. Weight
    elif choice == '5':
        lbs = float(input("Enter pounds: "))
        kg = lbs * 0.453592
        print(f"📐 {lbs} lbs = {kg:.2f} kg")
        
    # 6. Liquid Volume
    elif choice == '6':
        gal = float(input("Enter US gallons: "))
        liters = gal * 3.78541
        print(f"📐 {gal} gal = {liters:.2f} L")
        
    else:
        print("❌ Invalid choice. Please run the script again.")

# Run the program
if __name__ == "__main__":
    freedom_to_metric()
