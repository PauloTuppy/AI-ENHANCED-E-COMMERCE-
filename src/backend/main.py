"""
Archon Backend - FastAPI Application
Cloud-native backend for GKE deployment using Google Cloud services
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Optional
import asyncio
import os
import logging
from contextlib import asynccontextmanager

# Google Cloud imports
from google.cloud import aiplatform
from google.cloud import storage
from google.cloud import pubsub_v1
from google.cloud import tasks_v2
from google.cloud.sql.connector import Connector
import asyncpg
import sqlalchemy
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Environment variables
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT", "your-project-id")
REGION = os.getenv("GOOGLE_CLOUD_REGION", "us-central1")
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://user:password@localhost/archon")

# Global variables for Google Cloud services
connector = None
engine = None
SessionLocal = None
storage_client = None
publisher = None
tasks_client = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    global connector, engine, SessionLocal, storage_client, publisher, tasks_client
    
    # Initialize Google Cloud services
    logger.info("Initializing Google Cloud services...")
    
    # Initialize Vertex AI
    aiplatform.init(project=PROJECT_ID, location=REGION)
    
    # Initialize Cloud SQL connector
    connector = Connector()
    
    # Create async database engine
    engine = create_async_engine(DATABASE_URL, echo=True)
    SessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    
    # Initialize Cloud Storage client
    storage_client = storage.Client(project=PROJECT_ID)
    
    # Initialize Pub/Sub publisher
    publisher = pubsub_v1.PublisherClient()
    
    # Initialize Cloud Tasks client
    tasks_client = tasks_v2.CloudTasksClient()
    
    logger.info("All services initialized successfully")
    
    yield
    
    # Cleanup
    if connector:
        connector.close()
    if engine:
        await engine.dispose()
    
    logger.info("Application shutdown complete")

# Create FastAPI app with lifespan
app = FastAPI(
    title="Archon Backend",
    description="Cloud-native backend for GKE deployment",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class AgentRequest(BaseModel):
    prompt: str
    context: Dict
    agent_type: Optional[str] = "general"

class AgentResponse(BaseModel):
    response: str
    confidence: float
    metadata: Dict

class TransactionAnalysisRequest(BaseModel):
    user_id: str
    transaction_data: Dict

class ProductRecommendationRequest(BaseModel):
    user_id: str
    product_context: Dict

class MCPToolsResponse(BaseModel):
    tools: Dict[str, List[str]]

# Database dependency
async def get_db():
    """Get database session"""
    async with SessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "archon-backend"}

# Agent endpoints
@app.post("/api/agent/run", response_model=AgentResponse)
async def run_agent(request: AgentRequest, db: AsyncSession = Depends(get_db)):
    """Run AI agent with GKE microservice context"""
    try:
        logger.info(f"Running agent with type: {request.agent_type}")
        
        # Get microservice context via MCP
        context = await get_microservice_context(request.context)
        
        # Initialize Gemini 1.5 Pro model
        model = aiplatform.TextGenerationModel.from_pretrained("gemini-1.5-pro")
        
        # Create enhanced prompt with context
        enhanced_prompt = f"""
        You are an AI agent for GKE microservices in the Archon system.
        Agent Type: {request.agent_type}
        Context: {context}
        User request: {request.prompt}
        
        Provide a detailed response based on the context and your capabilities.
        """
        
        # Generate response using Vertex AI
        response = model.predict(
            prompt=enhanced_prompt,
            max_output_tokens=1024,
            temperature=0.2
        )
        
        # Store interaction in database (optional)
        await store_agent_interaction(db, request, response.text)
        
        return AgentResponse(
            response=response.text,
            confidence=0.85,  # Mock confidence score
            metadata={
                "agent_type": request.agent_type,
                "model": "gemini-1.5-pro",
                "tokens_used": len(response.text.split())
            }
        )
        
    except Exception as e:
        logger.error(f"Error running agent: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Agent execution failed: {str(e)}")

@app.post("/api/agent/transaction-analysis")
async def analyze_transaction(request: TransactionAnalysisRequest):
    """Analyze Bank of Anthos transactions for fraud detection"""
    try:
        # Get transaction data via MCP
        transaction_context = await get_bank_transaction_context(request.user_id)
        
        # Use Gemini for fraud analysis
        model = aiplatform.TextGenerationModel.from_pretrained("gemini-1.5-pro")
        
        analysis_prompt = f"""
        Analyze this Bank of Anthos transaction for potential fraud:
        User ID: {request.user_id}
        Transaction Data: {request.transaction_data}
        Historical Context: {transaction_context}
        
        Provide:
        1. Risk score (0-1, where 1 is highest risk)
        2. Suspicious patterns identified
        3. Recommended action
        4. Confidence level
        
        Format as JSON.
        """
        
        response = model.predict(
            prompt=analysis_prompt,
            max_output_tokens=512,
            temperature=0.1
        )
        
        # Publish result to Pub/Sub for further processing
        await publish_fraud_analysis_result(request.user_id, response.text)
        
        return {"analysis": response.text, "status": "completed"}
        
    except Exception as e:
        logger.error(f"Error analyzing transaction: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Transaction analysis failed: {str(e)}")

@app.post("/api/agent/product-recommendations")
async def get_product_recommendations(request: ProductRecommendationRequest):
    """Get product recommendations from Online Boutique"""
    try:
        # Get user context and product data via MCP
        user_context = await get_boutique_user_context(request.user_id)
        
        # Use Gemini for recommendation generation
        model = aiplatform.TextGenerationModel.from_pretrained("gemini-1.5-pro")
        
        recommendation_prompt = f"""
        Generate product recommendations for Online Boutique:
        User ID: {request.user_id}
        User Context: {user_context}
        Product Context: {request.product_context}
        
        Provide:
        1. Top 5 recommended products with reasons
        2. Personalization factors used
        3. Confidence scores for each recommendation
        
        Format as JSON.
        """
        
        response = model.predict(
            prompt=recommendation_prompt,
            max_output_tokens=1024,
            temperature=0.3
        )
        
        # Create async task for recommendation tracking
        await create_recommendation_tracking_task(request.user_id, response.text)
        
        return {"recommendations": response.text, "status": "completed"}
        
    except Exception as e:
        logger.error(f"Error generating recommendations: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Recommendation generation failed: {str(e)}")

# MCP (Microservice Control Plane) endpoints
@app.get("/api/mcp/tools", response_model=MCPToolsResponse)
async def list_mcp_tools():
    """List available MCP tools for microservices"""
    return MCPToolsResponse(
        tools={
            "bank_of_anthos": [
                "get_balance",
                "transfer_funds",
                "get_transaction_history",
                "analyze_spending_patterns"
            ],
            "online_boutique": [
                "get_products",
                "add_to_cart",
                "get_user_preferences",
                "track_product_views"
            ]
        }
    )

@app.post("/api/mcp/bank/balance")
async def get_bank_balance(account_id: str):
    """Get account balance from Bank of Anthos via MCP"""
    try:
        # This would integrate with the actual MCP server
        # For now, return mock data
        balance_data = await call_mcp_service("bank_of_anthos", "get_balance", {"account_id": account_id})
        return {"balance": balance_data.get("balance", 1234.56), "currency": "USD"}
    except Exception as e:
        logger.error(f"Error getting balance: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Balance retrieval failed: {str(e)}")

@app.post("/api/mcp/boutique/products")
async def get_boutique_products(category: Optional[str] = None):
    """Get products from Online Boutique via MCP"""
    try:
        # This would integrate with the actual MCP server
        products_data = await call_mcp_service("online_boutique", "get_products", {"category": category})
        return {"products": products_data.get("products", [])}
    except Exception as e:
        logger.error(f"Error getting products: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Product retrieval failed: {str(e)}")

# Storage endpoints
@app.post("/api/storage/upload")
async def upload_document(file_name: str, content: bytes):
    """Upload document to Cloud Storage"""
    try:
        bucket_name = f"{PROJECT_ID}-archon-documents"
        bucket = storage_client.bucket(bucket_name)
        blob = bucket.blob(file_name)
        
        blob.upload_from_string(content)
        
        return {"message": "Document uploaded successfully", "file_name": file_name}
    except Exception as e:
        logger.error(f"Error uploading document: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Document upload failed: {str(e)}")

@app.get("/api/storage/download/{file_name}")
async def download_document(file_name: str):
    """Download document from Cloud Storage"""
    try:
        bucket_name = f"{PROJECT_ID}-archon-documents"
        bucket = storage_client.bucket(bucket_name)
        blob = bucket.blob(file_name)
        
        content = blob.download_as_bytes()
        
        return {"content": content.decode('utf-8'), "file_name": file_name}
    except Exception as e:
        logger.error(f"Error downloading document: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Document download failed: {str(e)}")

# Helper functions
async def get_microservice_context(context: Dict) -> Dict:
    """Get context from microservices via MCP"""
    # This would integrate with the actual MCP server
    # For now, return enhanced context
    return {
        "service": context.get("service", "unknown"),
        "timestamp": "2025-01-19T10:00:00Z",
        "cluster_info": {
            "namespace": "default",
            "cluster": "archon-hackathon"
        },
        **context
    }

async def get_bank_transaction_context(user_id: str) -> Dict:
    """Get Bank of Anthos transaction context"""
    # Mock implementation - would call actual MCP service
    return {
        "user_id": user_id,
        "recent_transactions": [],
        "spending_patterns": {},
        "risk_factors": []
    }

async def get_boutique_user_context(user_id: str) -> Dict:
    """Get Online Boutique user context"""
    # Mock implementation - would call actual MCP service
    return {
        "user_id": user_id,
        "purchase_history": [],
        "preferences": {},
        "browsing_history": []
    }

async def call_mcp_service(service: str, method: str, params: Dict) -> Dict:
    """Call MCP service method"""
    # Mock implementation - would integrate with actual MCP server
    logger.info(f"Calling MCP service: {service}.{method} with params: {params}")
    return {"status": "success", "data": {}}

async def store_agent_interaction(db: AsyncSession, request: AgentRequest, response: str):
    """Store agent interaction in database"""
    # Mock implementation - would store in actual database
    logger.info(f"Storing agent interaction for type: {request.agent_type}")

async def publish_fraud_analysis_result(user_id: str, analysis: str):
    """Publish fraud analysis result to Pub/Sub"""
    try:
        topic_path = publisher.topic_path(PROJECT_ID, "fraud-analysis-results")
        message_data = {
            "user_id": user_id,
            "analysis": analysis,
            "timestamp": "2025-01-19T10:00:00Z"
        }
        
        # Convert to bytes
        message_bytes = str(message_data).encode('utf-8')
        
        # Publish message
        future = publisher.publish(topic_path, message_bytes)
        logger.info(f"Published fraud analysis result: {future.result()}")
        
    except Exception as e:
        logger.error(f"Error publishing to Pub/Sub: {str(e)}")

async def create_recommendation_tracking_task(user_id: str, recommendations: str):
    """Create Cloud Task for recommendation tracking"""
    try:
        parent = tasks_client.queue_path(PROJECT_ID, REGION, "recommendation-tracking")
        
        task = {
            "http_request": {
                "http_method": tasks_v2.HttpMethod.POST,
                "url": f"https://archon-backend/api/tasks/track-recommendations",
                "headers": {"Content-Type": "application/json"},
                "body": str({
                    "user_id": user_id,
                    "recommendations": recommendations
                }).encode('utf-8')
            }
        }
        
        response = tasks_client.create_task(parent=parent, task=task)
        logger.info(f"Created recommendation tracking task: {response.name}")
        
    except Exception as e:
        logger.error(f"Error creating Cloud Task: {str(e)}")

# Task handler endpoints
@app.post("/api/tasks/track-recommendations")
async def handle_recommendation_tracking(request: Dict):
    """Handle recommendation tracking task"""
    logger.info(f"Processing recommendation tracking for user: {request.get('user_id')}")
    # Implementation for tracking recommendation effectiveness
    return {"status": "processed"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8181,
        reload=True,
        log_level="info"
    )

