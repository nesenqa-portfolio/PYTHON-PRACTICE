# Quiz Program for my physics students

questions = (
"Cuál es  la fórmula del trabajo del roce? ",
"Cuál es la fórmula del caso II?",
"Cuál es la fórmula de la energía cinética? ",
"Cuál es la fórmula de la energía potencial? ",
"Cuál es la fórmula de Normal en plano inclinado? "
)

optiones =(("A. F=Nu","B. P=mg","C. Ec=1/2 mv^2","D. Wfr=-Nud"),
           ("A.Ema=Emb","B.Emc=Emd","C.Ema+Wfr =Emb","D. Ema-Wfr = Emb"),
           ("A.Ec = 1/2mv^2","B.Ep = mgh","C.Em = mgh","D. Wfr = mgh"),
           ("A.Ep= mgh","B.Ec= mgh","C.Em= mgh","D. Wfr= mgh"),
           ("A.N = mgcos(θ)","B.N = mgsen(θ)","C.N = mg","D.N = 0"))

answers = ("D","C","A","A","A")
guesses = []
score = 0
question_num = 0

for question in questions:
    print ("--------------**********----------------")
    print(question)
    for option in optiones[question_num]:
        print(option)

    guess = input("Enter (A, B, C, D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT!")
    else:
        print("MUHH MAL")
        print(f"{answers[question_num]} is the correct answer")
    question_num +=1

print("--------------**********----------------")
print("               RESULTS                  ")
print("--------------**********----------------")

print("Answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("Guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()

score = int(score/len(questions)*100)
print(f"your achived a score of: {score}% of accuracy")    