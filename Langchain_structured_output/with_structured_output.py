from langchain_openai import ChatOpenAI
from typing import TypedDict,Annotated,Literal,Optional
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

class Review(TypedDict):

    keythemes: Annotated[list[str], "Write key themes of the product from the review"]

    summary: Annotated[str, "write summary of the product from the review"]
    sentiment: Annotated[Literal["positive","negative"], "Return sentiment of the user from the review "]
    pros: Annotated[Optional[list[str]], "Specify the pros of the product "]
    cons: Annotated[Optional[list[str]], "Specify the cons of the product "]
    name: Annotated[Optional[str],"Specify the name of the Reviewer"]

structured_model = model.with_structured_output(Review)


result = structured_model.invoke(""" ⭐⭐⭐⭐☆ (4/5)

Product: Wireless Bluetooth Headphones

I've been using these headphones for about three weeks, and overall I'm really impressed. The sound quality is clear, with deep bass and crisp vocals. The active noise cancellation works well in cafes and while commuting, although it doesn't completely block loud conversations.

The battery life is excellent—I easily get around 35-40 hours on a single charge. They're also very comfortable to wear for long periods, even during work sessions.

On the downside, the ear cushions can get a bit warm after a couple of hours, and the companion app occasionally disconnects from the headphones. The touch controls also take some time to get used to.

Pros:
- Excellent sound quality
- Long battery life
- Comfortable fit
- Good noise cancellation
- Fast USB-C charging

Cons:
- Touch controls can be inconsistent
- App has occasional connectivity issues
- Ear cups become warm after extended use

Overall, this is a great value for the price. I would definitely recommend it to anyone looking for premium features without spending a fortune.
""")

print(result)

print(result["sentiment"])