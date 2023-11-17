import asyncio
import json
import ssl
import upstox_client
from Auth.userModel import Model
from stoxSockets.fetcher import instruments
import websockets
from google.protobuf.json_format import MessageToDict

import stoxSockets.init as pb

class client(Model, instruments):
    def __init__(self) -> None:
        super().__init__()
        instruments.fetchAllInstruments()

    def initClient():
        # Execute the function to fetch market data
        return asyncio.run(fetch_market_data(instruments= instruments.getKeys()))

def get_market_data_feed_authorize(api_version, configuration):
    """Get authorization for market data feed."""
    api_instance = upstox_client.WebsocketApi(
        upstox_client.ApiClient(configuration))
    api_response = api_instance.get_market_data_feed_authorize(api_version)
    return api_response


def decode_protobuf(buffer):
    """Decode protobuf message."""
    feed_response = pb.FeedResponse()
    feed_response.ParseFromString(buffer)
    return feed_response

def flatten_json(json_data:json, parent_key='', separator='|'):
    items = {}
    for key, value in json_data.items():
        new_key = f"{parent_key}{separator}{key}" if parent_key else key
        if isinstance(value, dict):
            items.update(flatten_json(value, new_key, separator))
        else:
            items[new_key] = str(value)
    return items

async def fetch_market_data(instruments:list):
    """Fetch market data using WebSocket and print it."""

    # Create default SSL context
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE

    # Configure OAuth2 access token for authorization
    configuration = upstox_client.Configuration()

    api_version = '2.0'
    configuration.access_token = client.getToken()

    # Get market data feed authorization
    response = get_market_data_feed_authorize(
        api_version, configuration)

    # Connect to the WebSocket with SSL context
    async with websockets.connect(response.data.authorized_redirect_uri, ssl=ssl_context) as websocket:
        print('Connection established')

        # await asyncio.sleep(1)  # Wait for 1 second
        # ["NSE_INDEX|Nifty Bank", "NSE_INDEX|Nifty 50"]
        # Data to be sent over the WebSocket
        data = {
            "guid": "someguid",
            "method": "sub",
            "data": {
                "mode": "full",
                "instrumentKeys": [instruments]
            }
        }

        # Convert data to binary and send over WebSocket
        binary_data = json.dumps(data).encode('utf-8')
        await websocket.send(binary_data)

        # Continuously receive and decode data from WebSocket
        while True:
            message = await websocket.recv()
            decoded_data = decode_protobuf(message)

            # Convert the decoded data to a dictionary
            data_dict = MessageToDict(decoded_data)
            returnable = ""
            j = json.loads(json.dumps(data_dict))
            # Flatten the JSON data
            flattened_data = flatten_json(j)

            # Display each data as a string
            for key, value in flattened_data.items():
                returnable = returnable + f"\n{key}: {value}"
            else:
            # Print the dictionary representation
                return returnable