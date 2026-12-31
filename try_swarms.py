# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = ["strands-agents==1.71.0", "openai-agents==0.30.0", "langgraph==1.3.6"]
# ///
"""Run with uv run --python 3.12 try_swarms.py

Three offline coordination checks. The SDKs execute real control flow.
The inference providers are deterministic stand-ins. No API key, cloud model,
model download, or account is needed. uv downloads dependencies on first use.
"""
import os
from operator import add
from threading import Barrier
from typing import Annotated, TypedDict

os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"
os.environ["OPENAI_AGENTS_DISABLE_TRACING"] = "1"
os.environ["OTEL_SDK_DISABLED"] = "true"
os.environ["AWS_EC2_METADATA_DISABLED"] = "true"

from agents import Agent as OAAgent, Model, ModelResponse, Runner, Usage, handoff, set_tracing_disabled
from langgraph.graph import START, END, StateGraph
from openai.types.responses import ResponseFunctionToolCall, ResponseOutputMessage, ResponseOutputText
from strands import Agent
from strands.multiagent import Swarm
from strands.models import Model as StrandsModel

set_tracing_disabled(True)


def check_strands():
    """Have triage hand control to a specialist via the SDK's actual handoff tool."""
    class Scripted(StrandsModel):
        def __init__(self, transfer=False):
            self.transfer = transfer

        def update_config(self, **options):
            pass

        def get_config(self):
            return {"model_id": "offline-example"}

        def structured_output(self, *args, **kwargs):
            raise NotImplementedError("No structured output in this example")

        async def stream(self, *args, **kwargs):
            yield {"messageStart": {"role": "assistant"}}
            transfer, self.transfer = self.transfer, False
            if transfer:
                tool = {"toolUseId": "call_1", "name": "handoff_to_agent"}
                yield {"contentBlockStart": {"start": {"toolUse": tool}, "contentBlockIndex": 0}}
                payload = '{"agent_name":"editor","message":"Check the spelling."}'
                yield {"contentBlockDelta": {"delta": {"toolUse": {"input": payload}}, "contentBlockIndex": 0}}
            else:
                yield {"contentBlockDelta": {"delta": {"text": "Correct spelling: receive."}, "contentBlockIndex": 0}}
            yield {"contentBlockStop": {"contentBlockIndex": 0}}
            yield {"messageStop": {"stopReason": "tool_use" if transfer else "end_turn"}}

    triage = Agent(name="triage", model=Scripted(True), callback_handler=None)
    editor = Agent(name="editor", model=Scripted(), callback_handler=None)
    team = Swarm([triage, editor], entry_point=triage, max_handoffs=4,
                 max_iterations=4, execution_timeout=30)
    result = team("Is 'recieve' spelled correctly?")
    route = [node.node_id for node in result.node_history]
    assert route == ["triage", "editor"], route
    assert "receive" in str(result.results["editor"].result)
    print("Strands      ", " -> ".join(route))


def check_openai():
    """Give the second agent ownership of the answer using a real SDK handoff."""
    class Scripted(Model):
        def __init__(self, item):
            self.item = item

        async def get_response(self, *args, **kwargs):
            return ModelResponse(output=[self.item], usage=Usage(), response_id=None)

        def stream_response(self, *args, **kwargs):
            raise NotImplementedError("Use non-streaming mode here")

    answer = ResponseOutputMessage(id="msg_1", role="assistant", type="message",
        status="completed", content=[ResponseOutputText(type="output_text", annotations=[],
                                                        text="Correct spelling: receive.")])
    transfer = ResponseFunctionToolCall(name="ask_editor", arguments="{}",
        call_id="call_1", type="function_call")
    editor = OAAgent(name="editor", model=Scripted(answer))
    triage = OAAgent(name="triage", model=Scripted(transfer),
                     handoffs=[handoff(editor, tool_name_override="ask_editor")])
    run = Runner.run_sync(triage, "Check 'recieve'.", max_turns=3)
    assert run.last_agent.name == "editor" and "receive" in run.final_output
    print("OpenAI SDK   ", run.last_agent.name, "owns the answer:", run.final_output)


def check_langgraph():
    """Dispatch two independent checks and join their results once."""
    class State(TypedDict):
        text: str
        findings: Annotated[list[str], add]
        answer: str

    # Both workers must enter before either can finish. Sequential execution fails.
    rendezvous = Barrier(2, timeout=10)

    def spelling(state: State):
        rendezvous.wait()
        return {"findings": ["recieve -> receive"] if "recieve" in state["text"] else []}

    def punctuation(state: State):
        rendezvous.wait()
        return {"findings": ["missing period"] if not state["text"].endswith(".") else []}

    graph = StateGraph(State)
    graph.add_node("spelling", spelling)
    graph.add_node("punctuation", punctuation)
    graph.add_node("summarize", lambda state: {"answer": ", ".join(sorted(state["findings"]))})
    for worker in ["spelling", "punctuation"]:
        graph.add_edge(START, worker)
    graph.add_edge(["spelling", "punctuation"], "summarize")
    graph.add_edge("summarize", END)
    result = graph.compile().invoke({"text": "We recieve reports", "findings": []},
                                    config={"max_concurrency": 2, "recursion_limit": 5})
    assert result["answer"] == "missing period, recieve -> receive", result
    print("LangGraph    ", "two concurrent checks joined:", result["answer"])


if __name__ == "__main__":
    check_strands()
    check_openai()
    check_langgraph()
