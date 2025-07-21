from tool_runner import run_tool
from web_search import web_search  
from memory import save_to_memory, load_memory
from logger import log
def main():
    print("🛡️ Pentest Agent Ready")
    history = load_memory()

    while True:
        cmd = input(">> Enter target domain or command (or 'exit'): ").strip()
        if cmd == "exit":
            break

        log(f"Received Command: {cmd}")
        search_result = web_search(cmd)
        print(f"\n🌐 Web Search Result:\n{search_result}\n")
        log(f"Web Result: {search_result}")

        tool_output = run_tool(cmd)
        log(f"Tool Output:\n{tool_output}")

        save_to_memory(cmd, tool_output)

if __name__ == "__main__":
    main()
