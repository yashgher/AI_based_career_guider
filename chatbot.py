import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser



# Load API key
load_dotenv()




# Initialize LLM
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

# Create prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI career guider. "
               "Explain everything about career guidance and education. "
               "with suitable examples."
               "dont give output for questions other than career guidance and education related topics just say wrong question,ask only career and education related questions "),

    MessagesPlaceholder(variable_name="history"),

    ("human", "{question}")
])

# Output parser
parser = StrOutputParser()

# Create chain
chain = prompt | model | parser

# Generate response using conversation history
def get_response(question, history):
    response = chain.invoke({
        "question": question,
        "history": history
    })

    return response



