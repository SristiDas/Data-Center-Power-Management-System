power = float(input("Enter power consumption in kW: "))
temperature = float(input("Enter server temperature: "))
servers = int(input("Enter number of active servers: "))
backup = float(input("Enter backup power percentage: "))

if power < 0 or temperature < 0 or servers < 0 or backup < 0 or backup > 100:
    print("Invalid input")

else:
    if temperature > 90:
        print("EMERGENCY SHUTDOWN!")
        print("Server temperature is extremely high.")

    else:
        if temperature < 40:
            print("Temperature Status: Optimal")

        elif temperature <= 60:
            print("Temperature Status: Normal")

        elif temperature <= 75:
            print("Temperature Status: Warning")

        else:
            print("Temperature Status: Critical")

        if power > 80:
            print("High power consumption detected")

            if backup < 20:
                print("POWER ALERT: Backup power is below 20%")
            else:
                print("Backup power is sufficient")

        if servers > 100:
            if temperature > 60:
                print("RECOMMENDATION: Perform load balancing")
            else:
                print("Server count is high, but temperature is under control")

print()
