temp = 25
# is_raining = False

# if temp >= 35 or temp < 0 or is_raining:
#   print('The outdoor event is canceled')
# else: 
#   print("The outdoor event is still scheduled")

is_sunny = True

if temp >= 28 and is_sunny:
  print('It is Hot outside')
  print("It is Sunny")
elif temp <= 0 and is_sunny:
  print('It is cold outside')
  print("It is Sunny")
elif 28 > temp > 0 and is_sunny:
  print('It is warm outside')

else:
  print("Go and find out")