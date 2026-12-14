from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP


# Create an MCP server
mcp = FastMCP(
    name="weather",
    host="0.0.0.0",  # only used for SSE transport (localhost)
    port=8000,  # only used for SSE transport (set this to any port)
)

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

@mcp.tool()
async def get_forecast(latitude: float, longitude: float) -> str:
    """Get weather forecast for a location.

    Args:
        latitude: Latitude of the location
        longitude: Longitude of the location
    """
    # First get the forecast grid endpoint
    points_url = f"{NWS_API}/points/{latitude},{longitude}"
    points_data = await make_nws_requests(points_url)

    if not points_data:
        return "Unable to fetch forecast data for this location."

    # Get the forecast URL from the points response
    forecast_url = points_data["properties"]["forecast"]
    forecast_data = await make_nws_requests(forecast_url)

    if not forecast_data:
        return "Unable to fetch detailed forecast."

    # Format the periods into a readable forecast
    periods = forecast_data["properties"]["periods"]
    forecasts = []
    for period in periods[:5]:  # Only show next 5 periods
        forecast = f"""
                {period['name']}:
                Temperature: {period['temperature']}°{period['temperatureUnit']}
                Wind: {period['windSpeed']} {period['windDirection']}
                Forecast: {period['detailedForecast']}
                """
        forecasts.append(forecast)

    return "\n---\n".join(forecasts)

##Run the server

if __name__ == "__main__":
    transport = "sse"
    if transport == "stdio":
        print("Running Server with stdio transport")
        mcp.run(transport="stdio")
    elif transport =="sse":
        print("Running Server with SSE Transport")
        mcp.run(transport="sse")
    else:
        raise ValueError(f"Unknown transport : {transport}")