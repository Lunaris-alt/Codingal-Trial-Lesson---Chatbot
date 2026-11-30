print("Welcome to your chatbot")
name = input("What's your name? ")
print(f"\nNice to meet you {name}!\n")
feeling = input("How are you feeling today? ")
if "good" in feeling.lower() or "great" in feeling.lower():
  print(f"\nGood to hear that!\n")
else: 
  print(f"\nI hope your day gets better\n")
hobby = input("What's your hobby? ")
print(f"\nWow {hobby} is a great thing to do!\n")