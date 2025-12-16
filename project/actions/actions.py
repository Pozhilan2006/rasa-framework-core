"""
Custom actions for the Rasa chatbot.

This module demonstrates the Action layer in the NLU → Dialogue → Action architecture.
"""

from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher


class ActionShowCapabilities(Action):
    """
    Custom action that explains the bot's capabilities.
    
    This action is triggered by the 'ask_capabilities' intent and demonstrates
    the separation between:
    - NLU: Intent recognition (handled by Rasa)
    - Dialogue: Routing to this action (handled by TEDPolicy)
    - Action: Business logic execution (handled here)
    """

    def name(self) -> Text:
        """Unique identifier for this action."""
        return "action_show_capabilities"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        """
        Execute the action.
        
        Args:
            dispatcher: Used to send messages back to the user
            tracker: Provides access to conversation history and slots
            domain: Contains the bot's domain configuration
            
        Returns:
            List of events (empty in this minimal implementation)
        """
        
        # Business logic: Prepare the capabilities message
        message = (
            "I am a Rasa Conversational AI Framework (Minimal Working Implementation).\n\n"
            "Current capabilities:\n"
            "✓ Natural Language Understanding (NLU)\n"
            "✓ Dialogue Management\n"
            "✓ Custom Action Execution\n\n"
            "This is a framework demonstration. "
            "Future extensions will include domain-specific features."
        )
        
        # Send the response to the user
        dispatcher.utter_message(text=message)
        
        # Return empty list (no events to add to the tracker)
        return []
