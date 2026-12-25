🍔 Twiggy Genie

Order Food from Any AI Assistant, over MCP

Twiggy Genie is an AI-powered food ordering application that allows users to discover restaurants, explore menus, manage their cart, and perform order operations through a conversational AI assistant.

The project integrates Gemini AI with the Model Context Protocol (MCP) to connect AI conversations with food ordering tools.

🚀 Features

- Search restaurants by city and cuisine.
- Explore restaurant menus.
- Search vegetarian and non-vegetarian dishes.
- Add dishes to the shopping cart.
- View and manage cart items.
- Preview orders before confirmation.
- Place orders with explicit user confirmation.
- Track order status.
- Cancel orders.

🛠️ Technologies Used

- Frontend: HTML, CSS, JavaScript
- Backend: Python, FastAPI
- AI Model: Google Gemini
- AI Integration: Model Context Protocol (MCP)
- MCP Framework: Python MCP SDK
- API Communication: HTTPX
- Dataset: JSON and CSV

📁 Project Structure

Twiggy-Genie/
│
├── backend/
│   └── main.py
│
├── mcp_server/
│   └── server.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── dataset/
│   ├── dishes.csv
│   ├── dishes.json
│   ├── intents.json
│   ├── restaurants.csv
│   └── restaurants.json
│
├── agent.py
├── .env
└── README.md

⚙️ Installation and Setup

1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL
cd Twiggy-Genie

2. Install Dependencies

pip install fastapi uvicorn mcp httpx google-genai python-dotenv

3. Configure API Key

Create a ".env" file in the project root directory.

GEMINI_API_KEY=your_api_key_here

Never upload your actual API key to GitHub.

4. Start the Backend

cd backend
python -m uvicorn main:app --reload

Backend URL:

"http://127.0.0.1:8000"

API Documentation:

"http://127.0.0.1:8000/docs"

5. Open the Frontend

Open "frontend/index.html" in your browser using VS Code Live Server or another local web server.

## 📸 Project Screenshots

### 1. Homepage
![Homepage](screenshots/homepage.png)

### 2. Restaurant Search
![Restaurant Search](screenshots/restaurant-search.png)

### 3. Menu Display
![Menu Display](screenshots/menu-display.png)

### 4. Cart Details
![Cart Details](screenshots/cart-details.png)

### 5. Order Confirmation
![Order Confirmation](screenshots/order-confirmation.png)

🔄 System Workflow

1. User enters a food-related request.
2. Gemini AI understands the user's message.
3. Gemini selects the appropriate MCP tool.
4. MCP server executes the requested operation.
5. Backend processes the request and accesses the dataset.
6. Tool results are returned to Gemini.
7. Gemini generates a response for the user.
8. The frontend displays the response.

🔐 Order Confirmation

Twiggy Genie requires explicit user confirmation before placing an order through the AI chat workflow.

Users can preview their cart and verify the total price before confirming.

⚠️ Project Limitations

- Restaurant and dish information comes from sample datasets.
- Cart and order information are stored in memory.
- Data may reset when the backend restarts.
- The project does not process real payments.
- Orders are simulated and are not sent to actual restaurants.

🎯 Future Enhancements

- Database integration for persistent storage.
- User authentication.
- Real restaurant API integration.
- Secure online payment integration.
- Live order status updates.
- Improved conversational AI capabilities.

👩‍💻 Project Information

Project Name: Twiggy Genie
Domain: Artificial Intelligence and Web Development
Core Integration: Gemini AI + Model Context Protocol (MCP)

---

Twiggy Genie demonstrates how AI assistants can interact with external tools and services through MCP to perform practical food ordering operations.