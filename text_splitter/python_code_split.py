from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

text = """
class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def introduce(self):
        print(f"My name is {self.name}. I am {self.age} years old.")

    def study(self):
        print(f"{self.name} is studying {self.course}.")

# Creating objects of the class
student1 = Student("Shishir", 21, "AI & ML")
student2 = Student("Rahul", 22, "Data Science")

# Calling methods
student1.introduce()
student1.study()

student2.introduce()
student2.study()

"""


splitter = RecursiveCharacterTextSplitter.from_language(
    language = Language.PYTHON,      # JAVASCRIPT, JAVA, MARKDOWN, PYTHON
    chunk_size = 200,
    chunk_overlap = 0
)

chunks = splitter.split_text(text)


print(len(chunks))
print(chunks[0])
