from langchain_community.document_loaders import WebBaseLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain.embeddings import SentenceTransformerEmbeddings
from langchain.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain.llms import HuggingFacePipeline
from transformers import pipeline
from langchain.text_splitter import RecursiveCharacterTextSplitter


def processURL(url):
    loader = WebBaseLoader(url)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=250, chunk_overlap=50)
    chunks = splitter.split_documents(docs)

    # Embed and store in FAISS
    embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
    vectorstore = FAISS.from_documents(chunks, embeddings)
    return 1,vectorstore

def getAnswer(vectorestore,question):
    # Load local HuggingFace model
    pipe = pipeline("text2text-generation", model="google/flan-t5-base", max_new_tokens=300)
    llm = HuggingFacePipeline(pipeline=pipe)

    retriever = vectorestore.as_retriever()
    # output = vectorstore.similarity_search(query)
    qa = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
    response= qa.run(question)
    return response