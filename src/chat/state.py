from typing import TypedDict


class ChatState(TypedDict):
    # Who is chatting
    session_id: str
    member_id: str

    # Full conversation history — list of {"role": "user"|"assistant", "content": "..."}
    messages: list[dict]

    # Fields Claude is trying to collect from the member
    extracted_fields: dict   # keys: claim_type, date_of_service, provider_name, billed_amount

    # Controls which node runs next
    # "collecting"  → still gathering fields
    # "confirming"  → all fields collected, waiting for member to confirm
    # "completed"   → claim submitted
    chat_status: str

    # The text response to send back to the member after this graph run
    response: str
