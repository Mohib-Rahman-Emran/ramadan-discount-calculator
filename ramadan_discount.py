# Ramadan Student Fee Discount Calculator

origfee = float(input("How much is the student's monthly fee (Afg): "))
ramdisc = float(input("How much Ramadan discount is given (%): "))

newfee = (1 - ramdisc / 100) * origfee

print(
    "The original fee is {} Afg, and a {}% discount is given to the student. "
    "Therefore, they have to pay only {} Afg.".format(origfee, ramdisc, newfee)
)
