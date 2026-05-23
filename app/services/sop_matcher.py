from app.constants.sops import SOP_RULES


def match_sop(message: str):

    message = message.lower()

    for sop_name, sop_data in SOP_RULES.items():

        keywords = sop_data["keywords"]

        for keyword in keywords:

            if keyword in message:

                return {
                    "matched_sop": sop_name,
                    "response": sop_data["response"]
                }

    return None