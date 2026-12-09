from typing import Any
import httpx
from mcp.server import fastmcp

##Intialzier fast MCP Server
mcp=fastmcp("Weather_API_Assistant")

#API
NEW_API = "https://api.weather.gov"
USER_AGENT = "weather-app/1.0"

async def make_nws_requests(url:str) -> dict[str,any] | None:
    "Make a request to the NWS API with proper handling...."
    headers = {
        "User-Agent" : USER_AGENT,
        "Accept": "application/geo+json"}

    async with httpx.AsyncClient() as Client:
        try:
            response=await Client.get(url,headers=headers,timeout=30.0)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error making request to {url}: {e}")
            return None

def format_we_get(feature: dict) -> str:
    "Format and Alert feature into a readble string."
    props = feature["properties"]
    return f""" 
        Event: {props.get('event', 'Unknown')}
        Area: {props.get('areaDesc', 'Unknown')}
        Severity: {props.get('severity', 'Unknown')}
        Description: {props.get('description', 'No description available')}
        Instructions: {props.get('instruction', 'No specific instructions provided')}
    """

##Important part 


            

