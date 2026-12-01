from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """ Technology learning demands curiosity, discipline, and patience because tools evolve rapidly. Students who practice daily gain confidence, improve problem solving, and move beyond memorization. Reading documentation, building small projects, and reflecting on mistakes strengthen understanding. Collaboration with peers introduces new perspectives and encourages better solutions through shared effort and communication.

Consistent effort and clear goals help learners transform knowledge into practical skills. Ethical responsibility ensures technology benefits society rather than harms it. By staying adaptable, curious, and resilient, individuals prepare for future challenges while contributing positively to communities, workplaces, and innovation driven environments through leadership, learning, collaboration, empathy, and purpose."""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0
)

chunks = splitter.split_text(text)
print(len(chunks))
print(chunks)
