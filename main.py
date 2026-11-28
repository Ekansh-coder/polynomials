import math 

#turn the polynomial into a list [maxdegreecoeffeicnt, ... mindegreecoeffecient]
def findpolynomial(li, terms):
    for term in li:
        if term == "":
            continue; #in cases of leading - and + 

        if 'x' in term:
            parts = term.split("x")
            coeffpart = parts[0]
            exppart = parts[1]

            #for coeffecients like x and -x
            if coeffpart == "" or coeffpart == "+":
                coeff = 1
            elif coeffpart == "-":
                coeff = -1
            else:
                coeff = int(coeffpart)

            #for exponents like x
            if exppart == "":
                exp = 1
            else:
                exp = int(exppart[1:])
        else: 
            #constant term
            coeff = int(term)
            exp = 0
        #in case of duplicate powers
        terms[exp] = terms.get(exp, 0) + coeff

    if not terms:
        return [0]

    #highest degree to 0 
    maxdegree = max(terms.keys())
    poly = []
    for deg in range(maxdegree, -1, -1):
        poly.append(terms.get(deg, 0))

    #remove leading 0s in case highest degree terms cancel
    while len(poly) > 1 and poly[0] == 0:
        poly.pop(0) 

    return poly #converted

def extractstuff(poly):
    if poly == [0]:
        return 0,0,[0]

    #factor -1 if leading coeffecient is negative
    sign = -1 if poly[0] < 0 else 1
    poly = [c * sign for c in poly]

    #factoring gcd
    commongcd = math.gcd(*poly)
    poly = [c // commongcd for c in poly]
    outside = sign * commongcd

    #remove trailing zeroes and factor x^k
    xpower = 0
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
        xpower += 1
    return outside, xpower, poly

def getdivisors(n):
    #just to get divisors efeciecntly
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

    while len(poly) > 2: #keep searching as degree is greater than 2
        ppossible = getdivisors(poly[-1]) #divisors of const
        qpossible = getdivisors(poly[0]) #divisors of leading coeff

        found = False
        for pmag in ppossible:
            for q in qpossible:
                #skip the unredicable ones first
                if math.gcd(pmag, q) != 1:
                    continue
                #try both p/q and -p/q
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

    #if reduced to degree 1 then its a linear factor 
    if len(poly) == 2:
        q, negp = poly[0], poly[1]
        factors.append((q, negp))
        roots.append(f"{-negp}/{q}" if q != 1 else f"{-negp}")
        poly = [1]

    return factors, poly, roots #returns factors and roots

def formatit(outside, xpower, factors, leftover):
    if outside == 0:
        return "0"
    result = ""
    hasotherfactors = (xpower > 0) or (len(factors) > 0) or (len(leftover) > 1)

    if outside == -1 and hasotherfactors:
        result+="-"
    elif outside != 1 or not hasotherfactors:
        result+=str(outside)

    if xpower == 1:
        result+="x"
    elif xpower>1:
        result += f"x^{xpower}"

    counts = {}
    for f in factors:
        counts[f] = counts.get(f,0) + 1

    for (q,negp), power in counts.items():
        xpart = "x" if q == 1 else f"{q}x"
        constpart = f" + {negp}" if negp > 0 else f" - {abs(negp)}"
        factorstr = f"({xpart}{constpart})"

        if power > 1:
            factorstr += f"^{power}"
        result += factorstr

    if len(leftover) > 1:
        n = len(leftover) - 1
        terms = []
        for i in range(len(leftover)):
            coeff = leftover[i]
            deg = n-i
            if coeff == 0:
                continue

            if not terms:
                signstr = "-" if coeff < 0 else ""
            else:
                signstr = " - " if coeff < 0 else " + "

            absc = abs(coeff)
            coeffstr = "" if (absc == 1 and deg > 0 ) else str(absc)

            if deg == 0:
                varstr = ""
            elif deg == 1:
                varstr = "x"
            else:
                varstr = f"x^{deg}"

            terms.append(f"{signstr}{coeffstr}{varstr}")
        result+=f"({''.join(terms)})"
    return result


def once():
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

    factoredform = formatit(outside, xpower, factors, leftover)
    print("Factored form:", formatit(outside, xpower, factors, leftover))
    print("Rational Roots:",", ".join(allroots) if allroots else "None")

#main stuff here

def main():
    print("FACTOR AND FIND ROOTS OF ANY POLYNOMIAL\n\n")
    once()
    while True:
        print()
        again = input("Try again? (y/n)")
        if again.strip().lower() in ("y" or "yes"):
            once()
        else:
            break
    
main()