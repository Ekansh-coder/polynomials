import math 




def findpolynomial(li, terms):
    for term in li:
        if term == "":
            continue;

        if 'x' in term:
            parts = term.split("x")
            coeffpart = parts[0]
            exppart = parts[1]

            if coeffpart == "" or coeffpart == "+":
                coeff = 1
            elif coeffpart == "-":
                coeff = -1
            else:
                coeff = int(coeffpart)

            if exppart == "":
                exp = 1
            else:
                exp = int(exppart[1:])
        else: #constant term
            coeff = int(term)
            exp = 0
        terms[exp] = terms.get(exp, 0) + coeff

    if not terms:
        return [0]

    maxdegree = max(terms.keys())
    poly = []
    for deg in range(maxdegree, -1, -1):
        poly.append(terms.get(deg, 0))

    while len(poly) > 1 and poly[0] == 0:
        poly.pop(0)

    return poly

#main stuff here

initial = input("Enter the polynomial: ")
s = initial.replace(" ","").replace("**","^").replace("-","+-")
#Now weve normalized all ambiguiity into a standard form

li = s.split("+")

terms = {} #exponent : coeffecient
 
poly = findpolynomial(li, terms)
#now poly stores the polynomial in this form
#[highestdegreecoeff, .... ,zerodegreecoeff]