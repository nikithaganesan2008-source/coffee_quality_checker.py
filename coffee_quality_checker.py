# Coffee Review System
 
def rate_coffee():
    print("\n=== Coffee Review System ===")
 
    coffee_name = input("Enter Coffee Name: ")
 
    ratings = {
        "Taste": int(input("Rate Taste (1-5): ")),
        "Aroma": int(input("Rate Aroma (1-5): ")),
        "Presentation": int(input("Rate Presentation (1-5): ")),
        "Value for Money": int(input("Rate Value for Money (1-5): "))
    }
 
    total = sum(ratings.values())
    average = total / len(ratings)
 
    if average >= 4.5:
        status = "⭐⭐⭐⭐⭐ Excellent"
    elif average >= 3.5:
        status = "⭐⭐⭐⭐ Very Good"
    elif average >= 2.5:
        status = "⭐⭐⭐ Good"
    else:
        status = "⭐⭐ Needs Improvement"
 
    print("\n----- Coffee Review Report -----")
    print("Coffee:", coffee_name)
 
    for category, score in ratings.items():
        print(f"{category}: {score}/5")
 
    print(f"\nAverage Rating: {average:.2f}/5")
    print("Overall Review:", status)
 
# Run Application
rate_coffee()
 
