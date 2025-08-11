from dotenv import load_dotenv

from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama

from third_parties.linkedin import scrape_linkedin_profile

load_dotenv()

if __name__ == "__main__":
    print("hello world")

    summary_template = """
        given the linkedin information {information} about a person from i want you to create:
        1. a short summary
        2. two interesting facts about them
    """

    summary_prompt_template = PromptTemplate(
        input_variables="information", template=summary_template
    )

    # llm = AzureChatOpenAI(
    #     azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    #     azure_deployment=os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"],
    #     openai_api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    #     temperature=0
    # )

    llm = ChatOllama(temperature=0, model="gemma3:12b")

    chain = summary_prompt_template | llm | StrOutputParser()
    linkedin_data = scrape_linkedin_profile(
        profile_url="https://www.linkedin.com/in/daniellim0510/"
    )
    res = chain.invoke(input={"information": linkedin_data})

    print(res)
