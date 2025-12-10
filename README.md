# Upstox api

This project demonstrates how to connect to the **Upstox WebSocket API (V3)** and stream **live market data** in real time. It subscribes to a list of instruments, receives protobuf-encoded data, decodes it into JSON format, and prints the results.

---

## 🚀 Getting Started

Follow the steps below to set up and run the WebSocket client on your system.

---

## ✅ Prerequisites

Make sure you have the following installed:

### **1. Python 3.8 or later**

Download Python from the official website if you haven't already.

### **2. Required Python packages**

Install the dependencies using pip:

```bash
pip install websockets asyncio protobuf requests
```

### **3. Protocol Buffers Compiler (`protoc`)**

You must install protoc to generate Python protobuf classes.

#### **Steps:**

1. Download protoc from the Google Protobuf GitHub releases page (ZIP file).
2. Extract the ZIP.
3. Add the `bin` folder to your system PATH.

Example for macOS/Linux:

```bash
export PATH=$PATH:/path/to/protoc/bin
```

Verify installation:

```bash
protoc --version
```

---

## 🛠 Generating Protobuf Classes

Navigate to the directory containing your `.proto` file(s) and run:

```bash
protoc --python_out=. *.proto
```

This will generate Python files like `MarketDataFeedV3_pb2.py`.

Import them in your code:

```python
import MarketDataFeedV3_pb2 as pb
```

A sample protobuf class file is included in this project.

---

## 🔧 Configuration

The script requires a valid **Upstox API access token**.

Open your script and update this line:

```python
access_token = 'ACCESS_TOKEN'
```

Replace `'ACCESS_TOKEN'` with your actual token.

---

## ▶️ Running the Script

Navigate to the project folder and run:

```bash
python3 websocket_client.py
```

Replace `websocket_client.py` with your script name if different.

---

## 📘 Understanding the Script

Below is a high‑level overview of how the WebSocket client works:

### **1. SSL Setup**

An SSL context is created to connect securely with the Upstox WebSocket server.

### **2. Authorization**

The script first calls Upstox’s REST API to fetch an authorized WebSocket URI.

### **3. WebSocket Connection**

The script establishes a WebSocket connection using the received URI.

### **4. Subscribing to Instruments**

For example:

```json
"instrumentKeys": ["NSE_INDEX|Nifty Bank", "NSE_INDEX|Nifty 50"]
```

### **5. Receiving Live Market Data**

Incoming messages are encoded using Protocol Buffers. The script:

* decodes them into a `FeedResponse` object
* converts the object to a Python dictionary
* prints it in readable JSON format

---

## 💬 Support

If you face issues or want help, feel free to reach out through the **Upstox Developer Community**.

---

## ⚠️ Disclaimer

This is a **sample educational script**. You may need to adjust parts of the code depending on your use case.

Make sure to:

* replace `'ACCESS_TOKEN'` with your actual Upstox access token
* update script names and instrument keys based on your requirements

---

If you want to add screenshots, folder structure, or detailed examples, let me know and I’ll enhance the README further!
