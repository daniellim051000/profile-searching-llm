import os
import requests

from dotenv import load_dotenv

load_dotenv()


def scrape_linkedin_profile(profile_url: str, mock: bool = False):
    """
    Scrape information from linkedin profiles
    manually scrape the information from linkedin profile
    """

    if mock:
        profile_url = "https://gist.githubusercontent.com/emarco177/859ec7d786b45d8e3e3f688c6c9139d8/raw/5eaf8e46dc29a98612c8fe0c774123a7a2ac4575/eden-marco-scrapin.json"

        response = requests.get(profile_url, timeout=10)
    else:
        api_url = "https://api.scrapin.io"
        person_profile_endpoint = "/v1/enrichment/profile"

        params = {"apikey": os.environ["SCRAPIN_API_KEY"], "linkedInUrl": profile_url}

        response = requests.get(
            api_url + person_profile_endpoint, params=params, timeout=10
        )

    data = response.json().get("person")

    # data = {
    #     k: v
    #     for k, v in data.items()
    #     if v not in ([], "", "", None) and k not in ["certifications"]
    # }

    print("====== Person Data here =======")
    print(data)

    return data


if __name__ == "__main__":
    print(
        scrape_linkedin_profile(
            profile_url="https://www.linkedin.com/in/daniellim0510/", mock=True
        )
    )
