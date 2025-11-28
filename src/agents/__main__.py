"""Main entry point for the OpenAI Agents CLI."""

import argparse
import asyncio
import sys
import os

# Add the src directory to the path so we can import agents
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from agents import Agent, Runner


def main() -> None:
    """Main entry point."""
    parser = argparse.ArgumentParser(description="OpenAI Agents CLI")
    parser.add_argument(
        "input", nargs="*", help="Input text to process"
    )
    parser.add_argument(
        "--instructions", "-i", default="You are a helpful assistant", help="Agent instructions"
    )
    
    args = parser.parse_args()
    
    if not args.input:
        print("Please provide input text to process")
        sys.exit(1)
        
    input_text = " ".join(args.input)
    
    # Create agent
    agent = Agent(name="CLI Assistant", instructions=args.instructions)
    
    # Run agent
    try:
        result = Runner.run_sync(agent, input_text)
        # Print result
        print(result.final_output)
    except Exception as e:
        print(f"Error running agent: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()