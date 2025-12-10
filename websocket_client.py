# Import necessary modules
import asyncio
import json
import ssl
import websockets
import requests
from google.protobuf.json_format import MessageToDict
import MarketDataFeedV3_pb2 as pb


def get_market_data_feed_authorize_v3():
    """Get authorization for market data feed."""
    
    access_token = "eyJ0eXAiOiJKV1QiLCJrZXlfaWQiOiJza192MS4wIiwiYWxnIjoiSFMyNTYifQ.eyJzdWIiOiI0NkNFWDgiLCJqdGkiOiI2OTM5MjllOWJmOTZhNjUyZmExOTFhYjMiLCJpc011bHRpQ2xpZW50IjpmYWxzZSwiaXNQbHVzUGxhbiI6ZmFsc2UsImlhdCI6MTc2NTM1Mzk2MSwiaXNzIjoidWRhcGktZ2F0ZXdheS1zZXJ2aWNlIiwiZXhwIjoxNzY1NDA0MDAwfQ.hnj1gg_24ptZ-oHKOE9HNWPYw1TP4fArRxceX1JGxHs"

    headers = {
        'Accept': 'application/json',
        'Authorization': f'Bearer {access_token}'
    }

    url = 'https://api.upstox.com/v3/feed/market-data-feed/authorize'

    try:
        api_response = requests.get(url=url, headers=headers)
        api_response.raise_for_status()
        return api_response.json()
    
    except requests.exceptions.RequestException as e:
        print("\n❌ HTTP Error while calling authorize API")
        print(e)
        return None


def decode_protobuf(buffer):
    """Decode protobuf message."""
    feed_response = pb.FeedResponse()
    feed_response.ParseFromString(buffer)
    return feed_response


async def fetch_market_data():
    """Fetch market data using WebSocket and print it."""

    # Get authorization
    response = get_market_data_feed_authorize_v3()

    if not response:
        print("\n❌ No response from authorize API. Stopping...")
        return

    # ------ ERROR HANDLING START ------
    if "data" not in response:
        print("\n❌ ERROR: 'data' field missing in API response.")
        print("🔍 Full response:")
        print(json.dumps(response, indent=4))
        return
    # ------ ERROR HANDLING END ------

    authorized_url = response["data"].get("authorized_redirect_uri")

    if not authorized_url:
        print("\n❌ ERROR: authorized_redirect_uri missing in 'data'")
        print(json.dumps(response, indent=4))
        return

    # SSL configuration
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE

    print(f"\n🔗 Connecting to WebSocket:\n{authorized_url}\n")

    try:
        async with websockets.connect(authorized_url, ssl=ssl_context) as websocket:
            print("✅ WebSocket connection established")

            await asyncio.sleep(1)

            data = {
                "guid": "someguid",
                "method": "sub",
                "data": {
                    "mode": "ltpc",
                    "instrumentKeys": ["NSE_INDEX|Nifty 50"]
                }
            }

            await websocket.send(json.dumps(data).encode('utf-8'))

            while True:
                message = await websocket.recv()
                decoded_data = decode_protobuf(message)
                data_dict = MessageToDict(decoded_data)
                print(json.dumps(data_dict))

    except Exception as e:
        print("\n❌ WebSocket connection failed:")
        print(e)


# Run script
asyncio.run(fetch_market_data())
