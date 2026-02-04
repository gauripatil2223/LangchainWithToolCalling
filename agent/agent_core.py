from langchain_classic.chains import LLMChain
from langchain_core.prompts import PromptTemplate
#from langchain.agents import AgentExecutor

from models.llm import get_llm
from tools.retriever_tool import document_retrieval
from tools.database_tool import employee_lookup as database_lookup

def run_agent(query: str):
    llm = get_llm()
    tools = [document_retrieval, database_lookup]

    # Prepare the tools info for the prompt
    tools_info = "\n".join([f"- {t.name}" for t in tools])

    template = f"""You are an AI assistant that can use the following tools:

{tools_info}

Question: {{input}}

Answer:"""

    prompt = PromptTemplate(
        input_variables=["input"],
        template=template
    )

    llm_chain = LLMChain(llm=llm, prompt=prompt)

    # Run the chain
    return llm_chain.run(input=query)