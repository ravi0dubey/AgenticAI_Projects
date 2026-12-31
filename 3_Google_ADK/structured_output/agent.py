from google.adk.agents import Agent
from pydantic import BaseModel, Field
from typing import Literal

class Enquiry(BaseModel):
    name:str | None = Field(default=None, description="Student's full name, properly capitalized")
    email: str | None = Field(default=None, description="Email address exactly as written")
    interested_in: list [Literal["GenAI","Data Science","MLOps","Deep Learning","Other"]]= Field(default= None,
        description= "AI course students are interested in")
    budget_cad : float | None = Field(default=None, ge=0, le=2500,
                                    description="Total budget in CAD as a plain number. Convert '$200' to 200")

root_agent=Agent(
    name="enquiry_agent",
    model="gemini-3.5-flash",
    description="Extracts student enquiry details from a message.",
    instruction="Read the student's message and extract their details."
                "If something is not mentioned, leave it empty. Never guess",
    output_schema=Enquiry,
    output_key ='enquiry'
)
