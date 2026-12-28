from google.adk.agents import Agent
from pydantic import BaseModel

class Enquiry(BaseModel):
    name:str
    email: str
    interested_in: str
    budget_inr : int

root_agent=Agent(
    name="enquiry_agent",
    model="gemini-3.5-flash",
    description="Extracts student enquiry details from a message.",
    instruction="Read the student's message and extract their details.",
    output_schema=Enquiry,
)
