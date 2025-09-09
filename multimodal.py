from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_text_splitters import RecursiveCharacterTextSplitter,HTMLHeaderTextSplitter
from langchain.vectorstores import Chroma
from langchain.embeddings import GoogleGenerativeAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader,UnstructuredImageLoader,UnstructuredHTMLLoader,UnstructuredWordDocumentLoader
from langchain_core.prompts import PromptTemplate
from langchain_core.chains import RetrievalQA
from langchain_core.output_parsers import StrOutputParser

from dotenv import load_dotenv
import os

load_dotenv()
#Load the model
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash",temperature=0.7, max_output_tokens=1024)

loader = PyPDFLoader("docs/sample.pdf")
document = loader.load()

#Split the document into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
texts = text_splitter.split_documents(document)

#Create the embeddings
embeddings = GoogleGenerativeAIEmbeddings('textembedding-gecko-001')
#Create the vector store
vectordb = Chroma.from_documents(texts, embeddings, collection_name="pdf_collection")
retriever = vectordb.as_retriever(search_type="similarity", search_kwargs={"k":3})

#Create the prompt template
template = """You are a helpful AI assistant. Use the following pieces of context to answer the question at the end.
If you don't know the answer, just say that you don't know, don't try to make up an answer.
{context}"""
prompt = PromptTemplate(
    input_variables=["context", "question"],
    template=template,
    output_parser=StrOutputParser()
)
#Create the QA chain
qa_chain = RetrievalQA.from_chain_type(llm=model, chain_type="stuff", retriever=retriever, chain_type_kwargs={"prompt": prompt})

#Function to answer questions
def answer_question(question):
    response = qa_chain.run(question)
    return response

if __name__ == "__main__":
    question = "What is the main topic of the document?"
    print("Question:", question)
    answer = answer_question(question)
    print("Answer:", answer)
