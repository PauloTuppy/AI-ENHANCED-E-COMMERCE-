"""
MCP (Microservice Control Plane) Server
Integrates with Bank of Anthos and Online Boutique microservices
"""

import asyncio
import logging
import json
from typing import Dict, List, Any, Optional
from datetime import datetime
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import httpx
from google.cloud import pubsub_v1
import os

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Environment variables
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT", "your-project-id")
BANK_SERVICE_URL = os.getenv("BANK_SERVICE_URL", "http://bank-of-anthos.default.svc.cluster.local")
BOUTIQUE_SERVICE_URL = os.getenv("BOUTIQUE_SERVICE_URL", "http://online-boutique.default.svc.cluster.local")
PUBSUB_TOPIC = os.getenv("PUBSUB_TOPIC", "mcp-events")

# Global variables
publisher = None
http_client = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    global publisher, http_client
    
    # Initialize services
    logger.info("Initializing MCP Server...")
    
    # Initialize Pub/Sub publisher
    publisher = pubsub_v1.PublisherClient()
    
    # Initialize HTTP client
    http_client = httpx.AsyncClient(timeout=30.0)
    
    logger.info("MCP Server initialized successfully")
    
    yield
    
    # Cleanup
    if http_client:
        await http_client.aclose()
    
    logger.info("MCP Server shutdown complete")

# Create FastAPI app
app = FastAPI(
    title="Archon MCP Server",
    description="Microservice Control Plane for Bank of Anthos and Online Boutique integration",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class MCPRequest(BaseModel):
    service: str
    method: str
    params: Dict[str, Any]
    request_id: Optional[str] = None

class MCPResponse(BaseModel):
    success: bool
    data: Any
    error: Optional[str] = None
    request_id: Optional[str] = None
    timestamp: str

class BankBalanceRequest(BaseModel):
    account_id: str

class BankTransferRequest(BaseModel):
    from_account: str
    to_account: str
    amount: float
    currency: str = "USD"

class BoutiqueProductRequest(BaseModel):
    category: Optional[str] = None
    limit: int = 20

class BoutiqueCartRequest(BaseModel):
    user_id: str
    product_id: str
    quantity: int = 1

# Health check
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "mcp-server"}

# Generic MCP endpoint
@app.post("/api/mcp/call", response_model=MCPResponse)
async def call_mcp_service(request: MCPRequest):
    """Generic MCP service call endpoint"""
    try:
        logger.info(f"MCP call: {request.service}.{request.method}")
        
        if request.service == "bank_of_anthos":
            result = await handle_bank_service(request.method, request.params)
        elif request.service == "online_boutique":
            result = await handle_boutique_service(request.method, request.params)
        else:
            raise HTTPException(status_code=400, detail=f"Unknown service: {request.service}")
        
        # Publish event to Pub/Sub
        await publish_mcp_event(request.service, request.method, request.params, result)
        
        return MCPResponse(
            success=True,
            data=result,
            request_id=request.request_id,
            timestamp=datetime.utcnow().isoformat()
        )
        
    except Exception as e:
        logger.error(f"MCP call failed: {str(e)}")
        return MCPResponse(
            success=False,
            data=None,
            error=str(e),
            request_id=request.request_id,
            timestamp=datetime.utcnow().isoformat()
        )

# Bank of Anthos endpoints
@app.post("/api/bank/balance")
async def get_bank_balance(request: BankBalanceRequest):
    """Get account balance from Bank of Anthos"""
    try:
        result = await handle_bank_service("get_balance", {"account_id": request.account_id})
        return {"balance": result}
    except Exception as e:
        logger.error(f"Error getting bank balance: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/bank/transfer")
async def transfer_funds(request: BankTransferRequest):
    """Transfer funds between accounts"""
    try:
        params = {
            "from_account": request.from_account,
            "to_account": request.to_account,
            "amount": request.amount,
            "currency": request.currency
        }
        result = await handle_bank_service("transfer_funds", params)
        return {"transfer": result}
    except Exception as e:
        logger.error(f"Error transferring funds: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/bank/transactions/{account_id}")
async def get_transaction_history(account_id: str, limit: int = 50):
    """Get transaction history for an account"""
    try:
        params = {"account_id": account_id, "limit": limit}
        result = await handle_bank_service("get_transaction_history", params)
        return {"transactions": result}
    except Exception as e:
        logger.error(f"Error getting transaction history: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Online Boutique endpoints
@app.post("/api/boutique/products")
async def get_boutique_products(request: BoutiqueProductRequest):
    """Get products from Online Boutique"""
    try:
        params = {"category": request.category, "limit": request.limit}
        result = await handle_boutique_service("get_products", params)
        return {"products": result}
    except Exception as e:
        logger.error(f"Error getting boutique products: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/boutique/cart/add")
async def add_to_cart(request: BoutiqueCartRequest):
    """Add product to user's cart"""
    try:
        params = {
            "user_id": request.user_id,
            "product_id": request.product_id,
            "quantity": request.quantity
        }
        result = await handle_boutique_service("add_to_cart", params)
        return {"cart": result}
    except Exception as e:
        logger.error(f"Error adding to cart: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/boutique/cart/{user_id}")
async def get_user_cart(user_id: str):
    """Get user's shopping cart"""
    try:
        params = {"user_id": user_id}
        result = await handle_boutique_service("get_cart", params)
        return {"cart": result}
    except Exception as e:
        logger.error(f"Error getting user cart: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/boutique/recommendations/{user_id}")
async def get_product_recommendations(user_id: str, limit: int = 10):
    """Get product recommendations for user"""
    try:
        params = {"user_id": user_id, "limit": limit}
        result = await handle_boutique_service("get_recommendations", params)
        return {"recommendations": result}
    except Exception as e:
        logger.error(f"Error getting recommendations: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Service handlers
async def handle_bank_service(method: str, params: Dict[str, Any]) -> Any:
    """Handle Bank of Anthos service calls"""
    try:
        if method == "get_balance":
            return await call_bank_api("/api/v1/balance", params)
        elif method == "transfer_funds":
            return await call_bank_api("/api/v1/transfer", params, method="POST")
        elif method == "get_transaction_history":
            return await call_bank_api("/api/v1/transactions", params)
        else:
            # Mock implementation for unsupported methods
            logger.warning(f"Mock implementation for bank method: {method}")
            return await mock_bank_response(method, params)
            
    except Exception as e:
        logger.error(f"Bank service error: {str(e)}")
        # Return mock data on error for demo purposes
        return await mock_bank_response(method, params)

async def handle_boutique_service(method: str, params: Dict[str, Any]) -> Any:
    """Handle Online Boutique service calls"""
    try:
        if method == "get_products":
            return await call_boutique_api("/api/v1/products", params)
        elif method == "add_to_cart":
            return await call_boutique_api("/api/v1/cart/add", params, method="POST")
        elif method == "get_cart":
            return await call_boutique_api("/api/v1/cart", params)
        elif method == "get_recommendations":
            return await call_boutique_api("/api/v1/recommendations", params)
        else:
            # Mock implementation for unsupported methods
            logger.warning(f"Mock implementation for boutique method: {method}")
            return await mock_boutique_response(method, params)
            
    except Exception as e:
        logger.error(f"Boutique service error: {str(e)}")
        # Return mock data on error for demo purposes
        return await mock_boutique_response(method, params)

async def call_bank_api(endpoint: str, params: Dict[str, Any], method: str = "GET") -> Any:
    """Call Bank of Anthos API"""
    try:
        url = f"{BANK_SERVICE_URL}{endpoint}"
        
        if method == "GET":
            response = await http_client.get(url, params=params)
        else:
            response = await http_client.post(url, json=params)
        
        response.raise_for_status()
        return response.json()
        
    except httpx.RequestError as e:
        logger.error(f"Bank API request error: {str(e)}")
        raise
    except httpx.HTTPStatusError as e:
        logger.error(f"Bank API HTTP error: {e.response.status_code}")
        raise

async def call_boutique_api(endpoint: str, params: Dict[str, Any], method: str = "GET") -> Any:
    """Call Online Boutique API"""
    try:
        url = f"{BOUTIQUE_SERVICE_URL}{endpoint}"
        
        if method == "GET":
            response = await http_client.get(url, params=params)
        else:
            response = await http_client.post(url, json=params)
        
        response.raise_for_status()
        return response.json()
        
    except httpx.RequestError as e:
        logger.error(f"Boutique API request error: {str(e)}")
        raise
    except httpx.HTTPStatusError as e:
        logger.error(f"Boutique API HTTP error: {e.response.status_code}")
        raise

async def mock_bank_response(method: str, params: Dict[str, Any]) -> Any:
    """Generate mock Bank of Anthos responses"""
    if method == "get_balance":
        return {
            "account_id": params.get("account_id"),
            "balance": 1234.56,
            "currency": "USD",
            "available_balance": 1200.00,
            "last_updated": datetime.utcnow().isoformat()
        }
    elif method == "transfer_funds":
        return {
            "transaction_id": f"txn_{datetime.utcnow().strftime('%Y%m%d%H%M%S')}",
            "from_account": params.get("from_account"),
            "to_account": params.get("to_account"),
            "amount": params.get("amount"),
            "currency": params.get("currency", "USD"),
            "status": "completed",
            "timestamp": datetime.utcnow().isoformat()
        }
    elif method == "get_transaction_history":
        return [
            {
                "transaction_id": f"txn_{i:04d}",
                "account_id": params.get("account_id"),
                "amount": 50.0 + (i * 25.0),
                "currency": "USD",
                "type": "debit" if i % 2 == 0 else "credit",
                "description": f"Transaction {i}",
                "timestamp": datetime.utcnow().isoformat()
            }
            for i in range(min(params.get("limit", 10), 10))
        ]
    else:
        return {"status": "success", "method": method, "params": params}

async def mock_boutique_response(method: str, params: Dict[str, Any]) -> Any:
    """Generate mock Online Boutique responses"""
    if method == "get_products":
        category = params.get("category")
        limit = params.get("limit", 20)
        return [
            {
                "product_id": f"prod_{i:04d}",
                "name": f"Product {i}",
                "description": f"High-quality product in {category or 'general'} category",
                "price": 29.99 + (i * 15.0),
                "currency": "USD",
                "category": category or "clothing",
                "image_url": f"https://example.com/images/product_{i}.jpg",
                "rating": 4.0 + (i % 10) * 0.1,
                "availability": True
            }
            for i in range(min(limit, 20))
        ]
    elif method == "add_to_cart":
        return {
            "user_id": params.get("user_id"),
            "product_id": params.get("product_id"),
            "quantity": params.get("quantity", 1),
            "added_at": datetime.utcnow().isoformat(),
            "cart_total": 3
        }
    elif method == "get_cart":
        return {
            "user_id": params.get("user_id"),
            "items": [
                {
                    "product_id": f"prod_{i:04d}",
                    "name": f"Product {i}",
                    "price": 29.99 + (i * 15.0),
                    "quantity": 1,
                    "subtotal": 29.99 + (i * 15.0)
                }
                for i in range(3)
            ],
            "total": 119.97,
            "currency": "USD"
        }
    elif method == "get_recommendations":
        return [
            {
                "product_id": f"rec_{i:04d}",
                "name": f"Recommended Product {i}",
                "price": 39.99 + (i * 20.0),
                "reason": f"Based on your purchase history",
                "confidence": 0.8 + (i * 0.05)
            }
            for i in range(min(params.get("limit", 10), 5))
        ]
    else:
        return {"status": "success", "method": method, "params": params}

async def publish_mcp_event(service: str, method: str, params: Dict[str, Any], result: Any):
    """Publish MCP event to Pub/Sub"""
    try:
        topic_path = publisher.topic_path(PROJECT_ID, PUBSUB_TOPIC)
        
        event_data = {
            "service": service,
            "method": method,
            "params": params,
            "result": result,
            "timestamp": datetime.utcnow().isoformat()
        }
        
        message_bytes = json.dumps(event_data).encode('utf-8')
        future = publisher.publish(topic_path, message_bytes)
        
        logger.info(f"Published MCP event: {service}.{method}")
        
    except Exception as e:
        logger.error(f"Error publishing MCP event: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "mcp_server:app",
        host="0.0.0.0",
        port=8051,
        reload=True,
        log_level="info"
    )

