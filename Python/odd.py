class Question:
    def __init__(self, question, options, answer):
        self.question = question
        self.options = options
        self.answer = answer

    def display(self):
        print(self.question)

        for option in self.options:
            print(option)

class Quiz:
    def __init__(self):
      self.questions = []
      self.score = 0 

    def add_question(self, question):
        self.questions.append(question)

    def start(self):
        for question in self.questions:
            question.display()
            user_answer = input("Enter your answer: ")

            if user_answer.lower() == question.answer.lower():
                print("Correct!")
                self.score += 1
            else:
                print(f"Wrong! The correct answer is: {question.answer}")

        print(f"Your final score is: {self.score}/{len(self.questions)}")

quiz = Quiz()

q1 = Question(
    "1.which language is used for ai?",
    ["A. Python", "B. Html", "C. CSS", "D. SQL"],
     "A")
q2 = Question(
    "2.which keyword is used to create a class?",
    ["A. function", "B. class", "C. def", "D. object"],
    "B")
q3 = Question(
    "3.which of the following is not a programming language?",
    ["A. Python", "B. Java", "C. HTML", "D. C++"],
    "C")
quiz.add_question(q1)
quiz.add_question(q2)
quiz.add_question(q3)

quiz.start()