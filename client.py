import asyncio
import os
import sys
import json
import re
import google.genai as genai

from mcp.client.session import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp.types import Tool

client_genai = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

async def execute_tool(session: ClientSession, tool_name: str, arguments: dict):
    """Execute a tool via the MCP server and return the result"""
    try:
        result = await session.call_tool(tool_name, arguments)
        return result.content[0].text if result.content else None
    except Exception as e:
        return f"Error executing {tool_name}: {str(e)}"


async def main():
    """Connect to the MCP server and interact with it via Gemini"""
    
    # Create server configuration
    server_params = StdioServerParameters(command="python", args=["server.py"])
    
    # Start the MCP server as a subprocess and connect via stdio
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            
            # Initialize the connection
            await session.initialize()
            
            # Get available tools from the server
            tools_response = await session.list_tools()
            available_tools = tools_response.tools
            
            print(f"Connected to MCP server with {len(available_tools)} tools available")
            print("Available tools:", [tool.name for tool in available_tools])
            print()
            
            # Ask for account ID upfront
            account_id = input("Please enter your account ID (default: 123456): ").strip() or "123456"
            print(f"Using account: {account_id}\n")
            
            # Interactive loop
            while True:
                user_input = input("\nYou: ")
                if user_input.lower() in {"exit", "quit"}:
                    break
                
                try:
                    # Build a tools description for Gemini
                    tools_description = "Available tools you can call:\n"
                    for tool in available_tools:
                        tools_description += f"- {tool.name}({', '.join([f'{p}' for p in (tool.inputSchema.get('properties', {}).keys() if hasattr(tool.inputSchema, 'get') else [])])}): {tool.description}\n"
                    
                    # First call to Gemini to determine which tool to use
                    prompt = f"""You are a banking assistant helping a customer with account ID: {account_id}

{tools_description}

User question: {user_input}

If you need information to answer this question, call the appropriate tool with its arguments.
Always include account_id="{account_id}" when the tool requires it.
Format tool calls as: TOOL_CALL: tool_name(arg1=value1, arg2=value2)"""
                    
                    response = client_genai.models.generate_content(
                        model="gemini-2.0-flash",
                        contents=prompt
                    )
                    
                    response_text = response.text
                    print("\nGemini thinking:", response_text)
                    
                    # Parse and execute tool calls
                    tool_pattern = r"TOOL_CALL:\s*(\w+)\((.*?)\)"
                    tool_calls = re.findall(tool_pattern, response_text)
                    
                    tool_results = []
                    for tool_name, args_str in tool_calls:
                        # Simple argument parser
                        args = {}
                        if args_str:
                            for arg in args_str.split(","):
                                if "=" in arg:
                                    key, val = arg.split("=", 1)
                                    key = key.strip().strip('"\'')
                                    val = val.strip().strip('"\'')
                                    # Keep account_id and description as strings, convert numbers for other fields
                                    if key in ["account_id", "description", "country", "category"]:
                                        args[key] = val
                                    else:
                                        try:
                                            args[key] = float(val) if "." in val else int(val)
                                        except:
                                            args[key] = val
                        
                        print(f"\n[Executing tool: {tool_name}({args})]")
                        result = await execute_tool(session, tool_name, args)
                        tool_results.append(f"{tool_name} returned: {result}")
                    
                    if tool_results:
                        # Call Gemini again with tool results to get final answer
                        final_prompt = f"""Based on the user question: "{user_input}"

And these tool results:
{chr(10).join(tool_results)}

Provide a clear, concise answer to the user's question."""
                        
                        final_response = client_genai.models.generate_content(
                            model="gemini-2.0-flash",
                            contents=final_prompt
                        )
                        
                        print("\nGemini:", final_response.text)
                    else:
                        print("\nGemini:", response_text)
                    
                except Exception as e:
                    print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())