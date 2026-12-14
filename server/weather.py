from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather_API_Assistant")
NWS_API = "https://api.weather.gov"
USER_AGENT = "weather-app/1.0"

async def make_nws_requests(url: str) -> dict[str, Any] | None:
    """Make a request to NWS API."""
    headers = {"User-Agent": USER_AGENT, "Accept": "application/geo+json"}
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            print(f"Error: {e}")
            return None

def format_weather_alert(feature: dict) -> str:
    "Format an alert feature into readable string."
    props = feature["properties"]

    return f"""
    Event: {props.get('event', 'Unknown')}
    Area: {props.get('areaDesc', 'Unknown')}
    Severity: {props.get('severity', 'Unknown')}
    Description: {props.get('description', 'No description available')}
    Instructions: {props.get('instruction', 'No instructions available')}
    """

@mcp.tool()
async def get_alerts(state: str) -> str:
    """Get weather alerts for a US state."""
    state = state.upper().strip()

    url = f"{NWS_API}/alerts/active/area/{state}"
    data = await make_nws_requests(url)

    if not data or "features" not in data:
        return "Unable to fetch weather alerts."
    
    if not data["features"]:
        return f"No active alerts found for {state}."
    alerts = [format_weather_alert(feature) for feature in data["features"]]
    return "\n---\n".join(alerts)


@mcp.resource("echo://{message}")
def echo_resource(message: str) -> str:
    """Echo a message as a resource"""
    return f"Resources echo: {message}"