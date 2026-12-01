# --------------> Add two thing in TypedKey (with small dataset)<---------------
# from langchain_google_genai import ChatGoogleGenerativeAI
# from dotenv import load_dotenv
# from typing import TypedDict,Annotated

# load_dotenv()

# model = ChatGoogleGenerativeAI()


# # create schema
# class Review(TypedDict):    # simple TypedDict  Annotated TypeDict

#     # simple TypedDict
#     # summary: str
#     # sentiment: str

#     # Annotated TypedDict
#     summary: Annotated[str, "A brief summary of the review"]
#     sentiment: Annotated[str, "Return statement of the review either negative, positive or neutral"]

# structured_model = model.with_structured_output(Review)

# result = structured_model.invoke("""The hardware is great, but the softwere feels bloated. There are too many pre-installed apps that I can't remove. Also, the UI looks outdated compared to other brands. Hoping for a softwere update to fix this.""")

# print(result)
# print(type(result))   # dict
# print(result['summary'])
# print(result['sentiment'])


# --------------> Add more thing in TypedKey(with large dataset) <---------------
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Optional,Literal

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-1.5-flash')


# create schema
class Review(TypedDict):    # simple TypedDict  Annotated TypeDict

    key_themes: Annotated[list[str],"write down all the key themes discussed in the review in a list"]
    summary: Annotated[str, "A brief summary of the review"]
    sentiment: Annotated[Literal["pos","neg"], "Return statement of the review either negative, positive or neutral"]
    pros: Annotated[Optional[list[str]],"write down all the pros inside a list"]
    cons: Annotated[Optional[list[str]],"write down all the cons inside a list"]
    name: Annotated[Optional[str],"write the name of the reviewer if mentioned in the review"]

structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""I purchased this wireless Bluetooth headphone about a month ago, and so far the experience has been excellent. The sound quality is clear with well-balanced bass and vocals, making it suitable for both music and calls. One of the biggest highlights is the battery life, which easily lasts over 20 hours with regular use.

The build quality feels premium and the ear cushions are soft, allowing me to wear it comfortably for long hours without any discomfort. Pairing with my smartphone was quick and hassle-free, and the Bluetooth connection remains stable even when I move around the house.

Delivery was fast and the packaging was secure. Considering the price, this product offers great value and meets all my expectations. I would definitely recommend it to anyone looking for reliable wireless headphones.
                                 
Review by shishir kumar
""")

print(result)
print(type(result))
print(result['name'])