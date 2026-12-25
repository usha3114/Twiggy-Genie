Twiggy Genie – System Architecture

1. Project Overview

Twiggy Genie is an AI-powered food ordering assistant that allows users to discover restaurants, explore menus, search for dishes, manage their shopping cart, place orders, track orders, and cancel orders through natural language conversations.

The application uses Google Gemini AI and the Model Context Protocol (MCP) to connect conversational AI with food-ordering tools.

2. Technology Stack

Component| Technology
Frontend| HTML, CSS, JavaScript
Backend| Python, FastAPI
AI Model| Google Gemini
AI Tool Integration| Model Context Protocol (MCP)
API Communication| HTTP / JSON
Dataset Storage| CSV and JSON
Frontend Hosting| Vercel
Backend Hosting| Render
Version Control| Git and GitHub

3. System Architecture

The system consists of four major components:

A. Frontend Layer

The frontend provides the user interface.

- "index.html" – Defines the application structure.
- "style.css" – Handles the visual design and layout.
- "script.js" – Manages user interactions and communicates with the backend.

Users interact with Twiggy Genie through a chat interface.

B. Backend Layer

The backend is developed using Python FastAPI.

Responsibilities include:

- Receiving user messages.
- Managing conversation requests.
- Communicating with Google Gemini.
- Connecting the AI assistant with MCP tools.
- Handling cart and order operations.
- Providing REST API endpoints.

Main backend file: "backend/main.py"

C. AI and MCP Layer

Google Gemini processes natural language messages and determines which tools are required.

The MCP server exposes food-ordering tools to the AI assistant.

Main MCP file: "mcp_server/server.py"

Available MCP tools include:

1. "search_restaurants"
2. "get_menu"
3. "search_dishes"
4. "add_to_cart"
5. "view_cart"
6. "remove_from_cart"
7. "preview_order"
8. "place_order"
9. "track_order"
10. "cancel_order"

The MCP server communicates with the FastAPI backend for cart and order operations.

D. Dataset Layer

The dataset folder contains sample restaurant and food information.

Files include:

- "restaurants.csv"
- "restaurants.json"
- "dishes.csv"
- "dishes.json"
- "intents.json"

These datasets support restaurant discovery, menu display, and dish searching.

4. System Workflow

1. The user opens the Twiggy Genie web application.
2. The user enters a food-related request in the chat interface.
3. The frontend sends the request to the FastAPI backend.
4. The backend communicates with Google Gemini.
5. Gemini identifies the appropriate MCP tool.
6. The MCP server executes the requested operation.
7. The backend returns the result to the frontend.
8. The frontend displays the response to the user.

For order placement, the system requires explicit user confirmation before processing the order.

5. Order Management Workflow

The order management process includes:

- Restaurant selection.
- Menu exploration.
- Dish selection.
- Adding items to the cart.
- Viewing and previewing the cart.
- Confirming and placing an order.
- Tracking an order using its Order ID.
- Cancelling an order.

6. Deployment Architecture

Frontend Deployment

Platform: Vercel

The frontend is deployed using the "frontend" directory.

Backend Deployment

Platform: Render

The FastAPI application is hosted on Render and provides API endpoints to the frontend.

Version Control

Platform: GitHub

The source code, documentation, datasets, and project screenshots are maintained in a public GitHub repository.

7. Security Considerations

- API keys are stored in environment variables.
- The ".env" file is excluded from Git using ".gitignore".
- A ".env.example" file provides the required environment-variable format.
- Order placement requires explicit confirmation.

8. Current Limitations

- Restaurant and dish information uses sample datasets.
- Cart and order information is stored in temporary in-memory storage.
- Data is not permanently stored in a database.
- Real restaurant integrations and payment processing are not implemented.
- Order tracking reflects the application's internal demo order status.

9. Future Enhancements

- Integrate a permanent database.
- Connect with real restaurant APIs.
- Implement secure payment integration.
- Add real-time order status updates.
- Improve authentication and user account management.

10. Conclusion

Twiggy Genie demonstrates how conversational AI and the Model Context Protocol can work together to provide a structured food-ordering experience through natural language interactions.