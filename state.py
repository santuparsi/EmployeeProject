# Define the shared graph state
from typing import TypedDict


class CustomerSupportState(TypedDict):

    # Original customer input
    customer_message: str

    # Information extracted by AI
    customer_name: str
    order_id: str
    intent: str
    issue_summary: str

    # Information retrieved from database
    order_status: str
    product_name: str
    delivery_date: str

    # Final AI response
    final_response: str