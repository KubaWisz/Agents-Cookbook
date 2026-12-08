import re
import json


#helper function that cleans up json formatting from model outputs
def parse_json_response(response):

    print("TRIMMED OUTPUT:\n" + response)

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

    print("\nFINISHED\n:" + response)

    return json.loads(response)