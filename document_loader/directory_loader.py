from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path='books',        # file path
    glob='*.pdf',        # file type
    loader_cls=PyPDFLoader    # file class
)

# docs = loader.load()

# print(len(docs))    # 209 (it count sum of all pdf pages)

# # you want see first page content with metadata

# print(docs[0].page_content)
# print(docs[0].metadata)



# -------------> load ------------>
# docs = loader.load()

# for document in docs:
#     print(document.metadata)

# -------------> lazy load ------------> (when we have more amount of data then i use lazy_load)
docs = loader.lazy_load()

for document in docs:
    print(document.metadata)
