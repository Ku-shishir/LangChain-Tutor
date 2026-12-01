from langchain_experimental.text_splitter import SemanticChunker
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

text_splitter = SemanticChunker(
    embeddings=GoogleGenerativeAIEmbeddings(model="models/text-embedding-004"),
    breakpoint_threshold_type="standard_deviation",
    breakpoint_threshold_amount=1
)


sample = """Artificial intelligence is transforming healthcare by enabling faster diagnosis and personalized treatment, while machine learning improves accuracy through data driven predictions. At the same time, AI is reshaping education by offering adaptive learning platforms, intelligent tutoring systems, and automated assessments that respond to individual student needs. Together, healthcare and education benefit from smarter decision making, efficiency, and improved outcomes through intelligent systems.

Climate change is one of the most critical global challenges today, affecting ecosystems, weather patterns, and human livelihoods. Rising temperatures, melting glaciers, and extreme weather events highlight the urgency of sustainable practices. Reducing carbon emissions, adopting renewable energy, and promoting environmental awareness are essential steps toward protecting the planet for future generations."""


docs = text_splitter.create_documents([sample])
print(len(docs))
print(docs)
