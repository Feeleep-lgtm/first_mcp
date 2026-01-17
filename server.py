
from fastmcp import FastMCP


from tools.calculator import calculator
from tools.timezone import get_current_time_in_timezone
from tools.unit_converter import convert_unit
from tools.weather import get_weather
from tools.currency import convert_currency

mcp = FastMCP(name="My Modular MCP Server - Tools Hub")



mcp.tool(calculator) 
mcp.tool(get_current_time_in_timezone) 
mcp.tool(convert_unit) 
mcp.tool(get_weather)
mcp.tool(convert_currency)


if __name__ == "__main__":
    mcp.run(transport="streamable-http", port=8000)
    