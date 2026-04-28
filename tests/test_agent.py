from google.adk.evaluation.agent_evaluator import AgentEvaluator
import pytest
import os

@pytest.mark.asyncio
async def test_hello_agent():
    """Test the agent's basic ability via a session file."""
    await AgentEvaluator.evaluate(
        agent_module="hello_agent",
        eval_dataset_file_path_or_dir="tests/hello_world.test.json",
        num_runs=1,
    )
