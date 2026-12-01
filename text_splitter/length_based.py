# from langchain_text_splitters import CharacterTextSplitter

# text = """Learning technology today requires curiosity, discipline, and patience, because tools evolve quickly and demand continuous adaptation. Students who practice daily build confidence, sharpen problem solving skills, and understand concepts beyond memorization. Reading documentation, experimenting with small projects, and asking thoughtful questions accelerate growth. Mistakes should be welcomed as feedback, not failure, guiding better decisions next time. Collaboration also matters; sharing ideas exposes different perspectives and improves outcomes. With consistent effort, clear goals, and ethical responsibility, learners can transform knowledge into meaningful solutions that benefit communities, industries, and society while preparing themselves for future challenges through learning, innovation, resilience, empathy, leadership."""

# splitter = CharacterTextSplitter(
#     chunk_size=100,
#     chunk_overlap=0,
#     separator=""
# )

# result = splitter.split_text(text)
# print(result)


# --------------> TextSplitter with document loader <----------------
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader


loader = PyPDFLoader("dl-curriculum.pdf")
docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator=""
)

result = splitter.split_documents(docs)
# print(result)
# print(len(result))

print(result[0].page_content)
print(result[0].metadata)
