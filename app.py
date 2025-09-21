# import autogen
# from autogen import UserProxyAgent, ConversableAgent
# from langchain.vectorstores import Chroma
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain.document_loaders import PyPDFLoader
# from langchain.memory import ConversationBufferMemory
# from langchain.embeddings import HuggingFaceEmbeddings
# from langchain.llms import OpenAI
# from langchain.chains import ConversationalRetrievalChain
# import openai
# # from langchain_community.vectorstores import FAISS
# # from langchain_community.docstore import InMemoryDocstore
# from langchain_community.llms import VLLMOpenAI
# llm = VLLMOpenAI(
#     openai_api_key="EMPTY",
#     openai_api_base="http://0.0.0.0:5001/v1",
#     model_name="mistralai/Mistral-7B-Instruct-v0.3",
#      model_kwargs={"stop": ["."]},
# )



# loaders=[PyPDFLoader('./EMNLP24.pdf')]
# docs=[]
# for file in loaders :
#     docs.extend(file.load())

# text_splitter=RecursiveCharacterTextSplitter(chunk_size=1000)
# docs=text_splitter.split_documents(docs)
# vectorstore = Chroma(
# collection_name="full_documents",
# embedding_function=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2", 
#                                            model_kwargs={'device': 'cpu'})
# )

# qa = ConversationalRetrievalChain.from_llm(
#     llm,
#     vectorstore.as_retriever(),
#     memory=ConversationBufferMemory(memory_key="chat_history", return_messages=True)
# )


# vectorstore.add_documents(docs)


# local_llm_config={
#     "config_list": [
#         {
#             "model": "mistralai/Mistral-7B-Instruct-v0.3", # Same as in vLLM command
#             "api_key": "NotRequired", # Not needed
#             "base_url": "http://0.0.0.0:5001/v1"  # Your vLLM URL, with '/v1' added
#         }
#     ],
#     "cache_seed": None,# Turns off caching, useful for testing different models
        
#     "functions": [
#         {
#             "name": "chat_docs",
#             "description": "Answer any chat_docs related questions",
#             "parameters": {
#                 "type": "object",
#                 "properties": {
#                     "question": {
#                         "type": "string",
#                         "description": "The question to ask in relation to chat_docs",
#                     }
#                 },
#                 "required": ["question"],
#             },
#         }
#     ],
        
# }

# def chat_docs(question):
#     response = qa({"question": question})
#     return response["answer"]


# # # Create the agent that uses the LLM.
# assistant = autogen.AssistantAgent("agent", llm_config=local_llm_config,system_message="")

# # Create the agent that represents the user in the conversation.
# user_proxy = autogen.UserProxyAgent(
#     name="user_proxy",
#     human_input_mode="NEVER",
#     max_consecutive_auto_reply=1,
#     code_execution_config={"work_dir": "docs"},
#     llm_config=local_llm_config,
#     system_message="""Reply TERMINATE if the task has been solved at full satisfaction.
# Otherwise, reply CONTINUE, or the reason why the task is not solved yet.""",
#     function_map={"chat_docs":chat_docs}
# )
# # user_proxy = UserProxyAgent("user", code_execution_config=False,system_message="")

# # Let the assistant start the conversation.  It will end when the user types exit.
# # assistant.initiate_chat(user_proxy, message="How can I help you today?")
# user_proxy.initiate_chat(
#     assistant,
#     message="Give a summary of the file EMNLP24.pdf and write the summary in a new text file"
# )

from autogen import UserProxyAgent, ConversableAgent, AssistantAgent

local_llm_config={
    "config_list": [
        {
            "model": "mistralai/Mistral-7B-Instruct-v0.3", # Same as in vLLM command
            "api_key": "NotRequired", # Not needed
            "base_url": "http://0.0.0.0:5001/v1"  # Your vLLM URL, with '/v1' added
        }
    ],
    "cache_seed": None,
    "temperature":0, # Turns off caching, useful for testing different models
}

# Create the agent that uses the LLM.
# assistant = ConversableAgent("agent", llm_config=local_llm_config,system_message="")
assistant = AssistantAgent("agent", llm_config=local_llm_config,system_message="You are specalizing in summarizing pdf files.")
# Create the agent that represents the user in the conversation.
# user_proxy = UserProxyAgent("user", code_execution_config={"work_dir": "docs"},system_message="")
user_proxy = UserProxyAgent(
    name="user_proxy",
    human_input_mode="NEVER",
    max_consecutive_auto_reply=8,
    is_termination_msg=lambda x: x.get("content","").rstrip().endswith("TERMINATE"),
    code_execution_config={"work_dir": "docs"},
    llm_config=local_llm_config,    
    system_message="""Reply TERMINATE if the task has been solved at full satisfaction.
Otherwise, reply CONTINUE, or the reason why the task is not solved yet.""",
    # function_map={"chat_docs":chat_docs}
)

# Let the assistant start the conversation.  It will end when the user types exit.
# assistant.initiate_chat(user_proxy, message="How can I help you today?")
task= """
Summarize EMNLP24.pdf file
"""

user_proxy.initiate_chat(assistant,message=task)