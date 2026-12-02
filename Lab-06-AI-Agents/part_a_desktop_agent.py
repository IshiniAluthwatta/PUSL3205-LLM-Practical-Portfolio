from langchain_core.tools import tool
from langchain_ollama import ChatOllama

import desktop_tools as dt
from agent_core import run_tool_loop


@tool
def current_datetime_tool() -> str:
    """Get the current local date, time, and timezone."""
    return dt.get_current_datetime()


@tool
def calculator_tool(expression: str) -> str:
    """Open Windows Calculator and enter a two-number calculation, e.g. 25*4."""
    return dt.open_calculator(expression)


@tool
def notepad_tool(text: str) -> str:
    """Open Notepad, focus its window, and type text into it."""
    return dt.open_and_type_notepad(text=text)


@tool
def file_search_tool(
    root_dir: str | None = "sandbox",
    pattern: str | None = "*",
    max_results: int | None = 25
) -> str:
    """Search the lab sandbox for files matching a glob such as *.pdf."""

    return dt.search_files(
        root_dir=root_dir or "sandbox",
        pattern=pattern or "*",
        max_results=25 if max_results is None else max_results
    )


@tool
def file_create_tool(file_path: str, content: str = "") -> str:
    """Create a new UTF-8 .txt file in sandbox, using a filename like test.txt. Never overwrite."""
    return dt.create_text_file(file_path=file_path, content=content)


@tool
def system_info_tool() -> str:
    """Get basic operating system, CPU, memory, and disk information."""
    return dt.get_system_info()


TOOLS = [
    current_datetime_tool,
    calculator_tool,
    notepad_tool,
    file_search_tool,
    file_create_tool,
    system_info_tool,
]


def build_llm(model_name: str = "llama3.2:3b", temperature: float = 0.0) -> ChatOllama:
    """Use the local model already verified in the laboratory."""
    return ChatOllama(model=model_name, temperature=temperature,
                      num_ctx=4096, num_predict=256,
                      keep_alive="15m", client_kwargs={"timeout": 120.0})


def main() -> None:
    print("Desktop Agent started. Type 'exit' or 'quit' to stop.\n")
    llm = build_llm()

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        # Part A tests each request independently; persistent memory is Part B.
        try:
            reply, _ = run_tool_loop(llm=llm, tools=TOOLS, user_input=user_input)
            print(f"Agent: {reply}\n")
        except Exception as exc:
            print(f"Agent request failed: {exc}\n")


if __name__ == "__main__":
    main()
