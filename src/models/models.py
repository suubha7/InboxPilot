from typing import Optional, Literal
from pydantic import BaseModel, Field

# moddel for the classifier
class Classifier(BaseModel):
    intent: Literal['Question', 'Complaint', 'Feedback', 'Spam']
    urgency: Optional[Literal['High', 'Medium', 'Low']]

# model for question and detection    
class Technical_Detector(BaseModel):
    question: Optional[str] = Field(description="Extract the Question from the email.")
    is_technical: bool = Field(description="Classify the question is technical or not.")

class IncomingEmail(BaseModel):
    sender: str
    subject: str
    body: str

class SendingEmail(BaseModel):
    subject: str = Field(description="professional subject for rending email")
    body: str = Field(description="Clear, Structured and Professional email body")