#%%
#Ask user for their name
username = input("What is your name? ")

# Remove any leading/trailing whitespace
username=username.strip()  

# capitalize the first letter of the name
username=username.capitalize()

# spliting names to first and last name
name_patrs = username.split(" ")
first_name = name_patrs[0]
last_name = name_patrs[-1]
# say hello to the user
response = "Hello, " + first_name + " " + last_name + "!"
response.title()
print(response)
# %%
