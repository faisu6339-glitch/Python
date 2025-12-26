'''Without f-strting Example'''
letter="Hey my name is {1} and I am from {0}"
country="India"
name="Faisal"
print(letter.format(country,name))

txt="For only {price:.2f} dollars!"
print(txt.format(price=79.0000999))

'''With f-strting Example'''
print(f"Hey my name is {name} and I am from {country}")

price=79.00000999
txt=f"For only {price:.2f} dollars!"
print(txt)

print(f"Hey my name is {{name}} and I am from {{country}}")