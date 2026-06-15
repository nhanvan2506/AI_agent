from dataclasses import dataclass, field
from typing import Dict, Any, List

from director_agent import DirectorAgent
from memory_manager import MemoryManager
from rag_pipeline import RAGPipeline
from safety_layer import SafetyLayer


@dataclass
class AgentState:
    conversation: List[dict] = field(default_factory=list)
    rapport_score: float = 5.0
    memory_tags: Dict[str, Any] = field(default_factory=dict)
    deliverables: Dict[str, bool] = field(default_factory=dict)


@dataclass
class AgentResponse:
    message: str
    state: AgentState
    safety_flags: dict


class NPCAgent:

    def __init__(
        self,
        persona_id: str,
        simulation_id: str
    ):
        self.persona_id = persona_id
        self.simulation_id = simulation_id

        self.state = AgentState()

        self.memory = MemoryManager()
        self.rag = RAGPipeline()
        self.director = DirectorAgent()
        self.safety = SafetyLayer()

    def handle_message(
        self,
        user_message: str
    ) -> AgentResponse:

        safety_result = self.safety.check(user_message)

        if safety_result["flagged"]:
            return AgentResponse(
                message="Let's stay focused on the Gucci leadership simulation.",
                state=self.state,
                safety_flags=safety_result
            )

        retrieved_context = self.rag.retrieve(
            user_message,
            simulation_id=self.simulation_id
        )

        director_hint = self.director.evaluate(
            self.state
        )

        system_prompt = self.build_system_prompt(
            retrieved_context,
            director_hint
        )

        assistant_message = self.call_llm(
            system_prompt,
            user_message
        )

        self.update_state(
            user_message,
            assistant_message
        )

        return AgentResponse(
            message=assistant_message,
            state=self.state,
            safety_flags=safety_result
        )

    def build_system_prompt(
        self,
        retrieved_context,
        director_hint
    ):

        return f"""
PERSONA: {self.persona_id}

MEMORY:
{self.state.memory_tags}

RAG:
{retrieved_context}

DIRECTOR:
{director_hint}
"""

    def call_llm(
        self,
        prompt,
        user_message
    ):
        return "Mock LLM response"

    def update_state(
        self,
        user_message,
        assistant_message
    ):

        self.state.conversation.append({
            "user": user_message,
            "assistant": assistant_message
        })