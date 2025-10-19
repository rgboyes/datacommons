import os
from datacommons_client.client import DataCommonsClient

if __name__ == "__main__":

    client = DataCommonsClient(api_key=os.environ["DATACOMMONS_API_KEY"])

    variables = [
        "worldBank/NY_GDP_PCAP_PP_KD", # GDP per capita, PPP (constant 2017 international $)
        "sdg/SL_EMP_PCAP.AGE--Y_GE15" # GDP per employee growth rates
    ]

    df = client.observations_dataframe(
        variable_dcids=variables,
        date="all",
        entity_dcids="all",
        entity_type="Country",
        parent_entity="Earth",
    )

    print(
        df[
            (df['variable'] == 'worldBank/NY_GDP_PCAP_PP_KD')
            & (df['entity'] == 'country/GBR')
        ]
    )