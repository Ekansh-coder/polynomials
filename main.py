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

def extractstuff(poly):
    if poly == [0]:
        return 0,0,[0]
    
    sign = -1 if poly[0] < 0 else 1
    poly = [c * sign for c in poly]

    commongcd = math.gcd(*poly)
    poly = [c // commongcd for c in poly]
    outside = sign * commongcd
 
    xpower = 0
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
        xpower += 1
    return outside, xpower, poly

def getdivisors(n):
    n = abs(n)
    divs = set()
    for i in range(1, math.isqrt(n) + 1):
        if n % i == 0:
            divs.add(i)
            divs.add(n//i)
    return sorted(divs)

def isroot(poly, p, q):
    #so if this returns true for p, q we know qx-p divides poly
    n = len(poly)-1
    total = 0
    for i in range(len(poly)):
        total+=poly[i] * (p**(n-i)) * (q**i)
    return total == 0 

def dividelinear(poly, p, q):
    quotient = [] 
    carry = 0
    for coeff in poly[:-1]:
        current = coeff+carry
        val = current//q
        quotient.append(val)
        carry = val * p
    return quotient

def findlinearfactors(poly):
    factors = [] #(q,-p) represents (qx-p)
    roots = []

    while len(poly) > 2:
        ppossible = getdivisors(poly[-1])
        qpossible = getdivisors(poly[0])

        found = False
        for pmag in ppossible:
            for q in qpossible:
                if math.gcd(pmag, q) != 1:
                    continue
                for p in (pmag, -pmag):
                    if isroot(poly, p, q):
                        factors.append((q,-p))
                        roots.append(f"{p}/{q}" if q != 1 else f"{p}")
                        poly = dividelinear(poly, p, q)
                        found = True
                        break
                if found:
                    break 
            if found:
                break
        if not found: 
            break #no rational roots, can not be factored

    if len(poly) == 2:
        q, negp = poly[0], poly[1]
        factors.append((q, negp))
        roots.append(f"{-negp}/{q}" if q != 1 else f"{-negp}")
        poly = [1]

    return factors, poly, roots #returns factors and roots

#main stuff here

initial = input("Enter the polynomial: ")
s = initial.replace(" ","").replace("**","^").replace("-","+-")
#Now weve normalized all ambiguiity into a standard form

li = s.split("+")

terms = {} #exponent : coeffecient
 
poly = findpolynomial(li, terms)
#now poly stores the polynomial in this form
#[highestdegreecoeff, .... ,zerodegreecoeff] 

outside, xpower, reducedpoly = extractstuff(poly)
factors, leftover, roots = findlinearfactors(reducedpoly)

allroots = ["0"] * xpower + roots

print("Outside constant:", outside)
print("Power of x:",xpower)
print("Linear Factors (q, -p)", factors)
print("Leftover unfactored poly:", leftover)
print("Roots:",allroots)