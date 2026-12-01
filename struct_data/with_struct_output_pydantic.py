from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Optional,Literal
from pydantic import BaseModel,Field

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-flash-latest')


# create schema
class Review(BaseModel):
    
    key_themes: list[str] = Field(description="write down all the key themes discussed in the review in a list")
    summary: str = Field(description="A brief summary of the review")
    sentiment: Literal["pos","neg"] = Field(description="Return statement of the review either negative, positive or neutral")
    pros: Optional[list[str]] = Field(default=None,description="write down all the pros inside a list")
    cons: Optional[list[str]] = Field(default=None,description="write down all the cons inside a list""write down all the cons inside a list")
    name: Optional[str] = Field(default=None,description="write the name of the reviewer if mentioned in the review")


structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""I purchased this wireless Bluetooth headphone about a month ago, and so far the experience has been excellent. The sound quality is clear with well-balanced bass and vocals, making it suitable for both music and calls. One of the biggest highlights is the battery life, which easily lasts over 20 hours with regular use.

The build quality feels premium and the ear cushions are soft, allowing me to wear it comfortably for long hours without any discomfort. Pairing with my smartphone was quick and hassle-free, and the Bluetooth connection remains stable even when I move around the house.

Delivery was fast and the packaging was secure. Considering the price, this product offers great value and meets all my expectations. I would definitely recommend it to anyone looking for reliable wireless headphones.
                                 
Review by shishir kumar
""")

print(result)
print(result.name)