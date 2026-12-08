import re
import json


#helper function that cleans up json formatting from model outputs
def parse_json_response(response):

    response = response.strip()

    # Remove markdown code fences if the model adds them
    response = re.sub(
        r"^```json\s*",
        "",
        response,
        flags=re.IGNORECASE
    )

    response = re.sub(
        r"\s*```$",
        "",
        response
    )

    return json.loads(response)