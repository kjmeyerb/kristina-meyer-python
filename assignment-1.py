bill = float(input("What was the bill amount? $"))
desired_total= float(input("How much would you like the total to be?"))
tip_rate = float(input("What tip percentage? "))
people_paying = float(input("How many people are splitting the check?"))

tip_amount = bill * (tip_rate / 100)
total = bill + tip_amount
tip_percent = tip_rate
total_per_person= total / people_paying

if total > desired_total:
  tip_or_total = input("Your total is greater than your desired total."
        " Would you rather determine the tip by your desired total?")

  if tip_or_total == "yes".lower():
    print(f"Your new tip rate is {((desired_total - bill) / bill *100):.2f}%.")
    new_rate = input("Would you like to proceed with this tip rate?")
    if new_rate == "yes".lower():
        tip_amount = desired_total - bill
        tip_percent = (tip_amount / bill) * 100
        total = desired_total
        total_per_person = desired_total / people_paying
      
  print("====================================")
  print("           TIP CALCULATOR           ")
  print("====================================")
  print(f"Bill:              ${bill:.2f}")
  print(f"Tip Rate:          {tip_percent:.2f}%")
  print(f"Tip:               ${tip_amount:.2f}")
  print(f"Total:             ${total:.2f}")
  print(f"Total per Person:  ${total_per_person:.2f}")
  print("====================================")

  
