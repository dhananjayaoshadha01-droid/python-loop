#You have a list of cloth types and find a cloth type for which you want to create a new variable and assigned that value then at break statement when you loop has found your favorite cloth type?
#Cloth_types = [“Skirt”, “T-shirt”, “Shirt”, “ Blouse”]

Cloth_types = ['Skirt', 'T-shirt', 'Shirt', ' Blouse']
favorite ="shirt"

for i in Cloth_types:
    print(i)
    if i ==favorite:
        print(" I found my favorite cloth type ")
        break