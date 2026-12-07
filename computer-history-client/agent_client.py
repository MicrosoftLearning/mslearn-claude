"""Lab starter for interacting with a Claude model in Microsoft Foundry.

Complete the three marked sections using the code in the lab instructions.
"""

import os
import logging
from dataclasses import dataclass, field
from anthropic import AnthropicError
from anthropic.types import MessageParam
from azure.core.exceptions import AzureError
from dotenv import load_dotenv


# Import Azure Identity and Anthropic client libraries



# Load environment variables
load_dotenv()

logger = logging.getLogger(__name__)


@dataclass
class AgentReply:
    text: str
    images: list[dict[str, str]] = field(default_factory=list)
    image_errors: list[str] = field(default_factory=list)


class AgentClient:
    """Client for interacting with a Claude model deployed in Foundry."""
    
    def __init__(self):
        """Initialize the agent client with authentication and endpoint."""
        self.endpoint = os.getenv("ANTHROPIC_ENDPOINT")
        if not self.endpoint:
            raise ValueError("ANTHROPIC_ENDPOINT not found in environment variables")
        self.deployment_name = os.getenv("MODEL_DEPLOYMENT_NAME")
        if not self.deployment_name:
            raise ValueError("MODEL_DEPLOYMENT_NAME not found in environment variables")
        self.system_prompt = (
            "You are an expert in the history of computing and AI. You only answer "
            "questions about significant people and events in the development of "
            "computing, and about notable vintage computers. Do not engage in "
            "conversations on any topic that is unrelated to computing history."
        )
    


        # Create Anthropic client authenticated with Azure credentials
        raise NotImplementedError("Add the authenticated Anthropic client code from the lab.")
 

        
        # Maintain conversation history (last 10 exchanges)
        self.conversation_history: list[MessageParam] = []
        self.max_history = 10
    
    def send_message(self, user_message: str, image_url: str | None = None) -> AgentReply:
        """
        Send a message to Claude and return the response.
        
        Args:
            user_message: The text message from the user
            image_url: Optional validated PNG or JPEG data URL
            
        Returns:
            The response text in the reply format expected by the Flask UI
        """
        user_entry: MessageParam = {
            "role": "user",
            "content": user_message
        }
        if image_url is not None:
            header, encoded = image_url.split(",", 1)
            user_entry["content"] = [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": "image/png" if header == "data:image/png;base64" else "image/jpeg",
                        "data": encoded
                    }
                },
                {"type": "text", "text": user_message}
            ]
        
        try:
            # Initialize assistant message variable
            assistant_message = ""



            # Send prompt with full conversation history and get response
            raise NotImplementedError("Add the Claude message request and response code from the lab.")

            if not assistant_message:
                raise ValueError("Claude returned no text response.")
            
            # Commit the exchange only after the request succeeds.
            self.conversation_history.append(user_entry)
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            # Count user messages in history to enforce max_history limit
            user_message_count = sum(1 for entry in self.conversation_history if entry["role"] == "user")
            if user_message_count > self.max_history:
                # Remove oldest user-assistant pair
                for i, entry in enumerate(self.conversation_history):
                    if entry["role"] == "user":
                        del self.conversation_history[i:i+2]
                        break

            return AgentReply(text=assistant_message)
            
        except (AnthropicError, AzureError, ValueError) as e:
            logger.exception("Error communicating with Claude")
            raise RuntimeError("Unable to contact the Claude model. Please try again.") from e
    
    def reset_conversation(self):
        """Clear the conversation history."""
        self.conversation_history = []
