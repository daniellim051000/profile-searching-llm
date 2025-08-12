import os
from dotenv import load_dotenv

from langchain_core.prompts import PromptTemplate
from langchain_openai import AzureChatOpenAI

from third_parties.linkedin import scrape_linkedin_profile
from agents.linkedin_lookup import lookup as linkedin_lookup_agent
from output_parser import summary_parser

load_dotenv()


def ice_break_with(name: str) -> str:
    linkedin_username = linkedin_lookup_agent(name=name)
    linkedin_data = scrape_linkedin_profile(profile_url=linkedin_username)

    summary_template = """
        given the linkedin information {information} about a person from i want you to create:
        1. a short summary
        2. two interesting facts about them

        use information from Linkedin
        \n {format_instructions}
    """

    summary_prompt_template = PromptTemplate(
        input_variables="information",
        template=summary_template,
        partial_variables={
            "format_instructions": summary_parser.get_format_instructions()
        },
    )

    llm = AzureChatOpenAI(
        azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
        azure_deployment=os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"],
        openai_api_version=os.environ["AZURE_OPENAI_API_VERSION"],
        temperature=0,
    )

    # llm = ChatOllama(temperature=0, model="gemma3:12b")

    # chain = summary_prompt_template | llm | StrOutputParser()

    chain = summary_prompt_template | llm | summary_parser

    res = chain.invoke(input={"information": linkedin_data})

    print(res)


if __name__ == "__main__":
    load_dotenv()
    print("Ice Break Enter")
    ice_break_with(name="Daniel Lim Zheng Yu Full Stack Engineer")
