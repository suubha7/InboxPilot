from src.email.email_client import EmailClient
from src.workflow.agent_workflow import workflow
import time

client = EmailClient()

def run_agent(client, workflow):
    print("Agent started. Press Ctrl + C to stop.")

    try:
        while True:
            incoming = client.receive_email()

            if incoming is None:
                print("No new emails. Waiting...")
                time.sleep(10)
                continue

            # initial state for workflow
            state = {
                "email_text": incoming['subject'] + incoming['body'],
                "recipient_email": incoming['sender'],
                "email_id": incoming['email_id']
            }

            # Run LangGraph workflow
            result = workflow.invoke(state)

            print(result)
            print(result['response'])

            time.sleep(30)

    except KeyboardInterrupt:
        print("\nShutting down agent gracefully...")

run_agent(client, workflow)