"""
Transaction Agent for Bank of Anthos Integration
Uses Google ADK (Agent Development Kit) for AI agent functionality
"""

import asyncio
import logging
from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta

from google.cloud import aiplatform
from google.adk.agents import Agent
from google.adk.tools import function_tool

logger = logging.getLogger(__name__)

@dataclass
class TransactionData:
    """Transaction data structure"""
    transaction_id: str
    user_id: str
    amount: float
    currency: str
    merchant: str
    category: str
    timestamp: datetime
    location: Optional[str] = None
    payment_method: Optional[str] = None

@dataclass
class FraudAnalysisResult:
    """Fraud analysis result structure"""
    risk_score: float  # 0.0 to 1.0
    risk_level: str    # LOW, MEDIUM, HIGH, CRITICAL
    suspicious_patterns: List[str]
    recommended_action: str
    confidence: float
    analysis_timestamp: datetime

class TransactionAgent:
    """AI Agent for transaction analysis and fraud detection"""
    
    def __init__(self, project_id: str, region: str = "us-central1"):
        self.project_id = project_id
        self.region = region
        self.model_name = "gemini-1.5-pro"
        
        # Initialize Vertex AI
        aiplatform.init(project=project_id, location=region)
        
        # Initialize the agent with tools
        self.agent = Agent(
            model=self.model_name,
            tools=[
                self.analyze_transactions,
                self.get_balance,
                self.get_transaction_history,
                self.detect_anomalies,
                self.calculate_risk_score,
                self.get_merchant_reputation
            ],
            instruction="""
            You are a secure banking assistant specialized in transaction analysis and fraud detection.
            
            Your capabilities include:
            1. Analyzing individual transactions for fraud indicators
            2. Detecting patterns across multiple transactions
            3. Calculating risk scores based on various factors
            4. Providing actionable recommendations for suspicious activities
            
            Always prioritize security and accuracy in your analysis.
            Provide clear explanations for your risk assessments.
            """
        )
        
        logger.info(f"TransactionAgent initialized for project {project_id}")

    @function_tool
    async def analyze_transactions(self, user_id: str, transaction_data: Dict) -> FraudAnalysisResult:
        """Analyze Bank of Anthos transactions for fraud indicators"""
        try:
            logger.info(f"Analyzing transactions for user {user_id}")
            
            # Parse transaction data
            transaction = TransactionData(**transaction_data)
            
            # Get historical context
            history = await self.get_transaction_history(user_id, days=30)
            
            # Detect anomalies
            anomalies = await self.detect_anomalies(transaction, history)
            
            # Calculate risk score
            risk_score = await self.calculate_risk_score(transaction, anomalies)
            
            # Determine risk level
            risk_level = self._determine_risk_level(risk_score)
            
            # Generate suspicious patterns list
            suspicious_patterns = self._identify_suspicious_patterns(transaction, anomalies)
            
            # Generate recommendation
            recommendation = self._generate_recommendation(risk_level, suspicious_patterns)
            
            result = FraudAnalysisResult(
                risk_score=risk_score,
                risk_level=risk_level,
                suspicious_patterns=suspicious_patterns,
                recommended_action=recommendation,
                confidence=0.85,  # Mock confidence score
                analysis_timestamp=datetime.utcnow()
            )
            
            logger.info(f"Transaction analysis completed: Risk Level {risk_level}, Score {risk_score}")
            return result
            
        except Exception as e:
            logger.error(f"Error analyzing transactions: {str(e)}")
            raise

    @function_tool
    async def get_balance(self, account_id: str) -> Dict:
        """Get real balance from Bank of Anthos"""
        try:
            # Mock implementation - would integrate with actual Bank of Anthos API
            logger.info(f"Fetching balance for account {account_id}")
            
            # Simulate API call to Bank of Anthos
            await asyncio.sleep(0.1)  # Simulate network delay
            
            balance_data = {
                "account_id": account_id,
                "balance": 1234.56,
                "currency": "USD",
                "available_balance": 1200.00,
                "pending_transactions": 2,
                "last_updated": datetime.utcnow().isoformat()
            }
            
            return balance_data
            
        except Exception as e:
            logger.error(f"Error fetching balance: {str(e)}")
            raise

    @function_tool
    async def get_transaction_history(self, user_id: str, days: int = 30) -> List[Dict]:
        """Get transaction history for the user"""
        try:
            logger.info(f"Fetching transaction history for user {user_id} (last {days} days)")
            
            # Mock implementation - would integrate with actual Bank of Anthos API
            await asyncio.sleep(0.2)  # Simulate network delay
            
            # Generate mock transaction history
            history = []
            for i in range(10):  # Mock 10 recent transactions
                transaction = {
                    "transaction_id": f"txn_{i:04d}",
                    "user_id": user_id,
                    "amount": 50.0 + (i * 25.0),
                    "currency": "USD",
                    "merchant": f"Merchant_{i % 5}",
                    "category": ["grocery", "gas", "restaurant", "retail", "online"][i % 5],
                    "timestamp": (datetime.utcnow() - timedelta(days=i)).isoformat(),
                    "location": f"City_{i % 3}",
                    "payment_method": "credit_card"
                }
                history.append(transaction)
            
            return history
            
        except Exception as e:
            logger.error(f"Error fetching transaction history: {str(e)}")
            raise

    @function_tool
    async def detect_anomalies(self, transaction: TransactionData, history: List[Dict]) -> List[str]:
        """Detect anomalies in the transaction compared to historical patterns"""
        try:
            anomalies = []
            
            if not history:
                return anomalies
            
            # Calculate average transaction amount
            avg_amount = sum(t.get("amount", 0) for t in history) / len(history)
            
            # Check for amount anomalies
            if transaction.amount > avg_amount * 3:
                anomalies.append("unusually_high_amount")
            
            # Check for time anomalies (transactions at unusual hours)
            hour = transaction.timestamp.hour
            if hour < 6 or hour > 22:
                anomalies.append("unusual_time")
            
            # Check for location anomalies
            recent_locations = [t.get("location") for t in history[:5]]
            if transaction.location and transaction.location not in recent_locations:
                anomalies.append("new_location")
            
            # Check for merchant anomalies
            recent_merchants = [t.get("merchant") for t in history[:10]]
            if transaction.merchant not in recent_merchants:
                anomalies.append("new_merchant")
            
            # Check for frequency anomalies
            today_transactions = [
                t for t in history 
                if datetime.fromisoformat(t["timestamp"]).date() == transaction.timestamp.date()
            ]
            if len(today_transactions) > 10:
                anomalies.append("high_frequency")
            
            logger.info(f"Detected anomalies: {anomalies}")
            return anomalies
            
        except Exception as e:
            logger.error(f"Error detecting anomalies: {str(e)}")
            return []

    @function_tool
    async def calculate_risk_score(self, transaction: TransactionData, anomalies: List[str]) -> float:
        """Calculate risk score based on transaction and anomalies"""
        try:
            base_score = 0.1  # Base risk score
            
            # Add risk based on anomalies
            anomaly_weights = {
                "unusually_high_amount": 0.3,
                "unusual_time": 0.2,
                "new_location": 0.25,
                "new_merchant": 0.15,
                "high_frequency": 0.2
            }
            
            for anomaly in anomalies:
                base_score += anomaly_weights.get(anomaly, 0.1)
            
            # Add risk based on transaction amount
            if transaction.amount > 1000:
                base_score += 0.1
            elif transaction.amount > 5000:
                base_score += 0.2
            
            # Cap the risk score at 1.0
            risk_score = min(base_score, 1.0)
            
            logger.info(f"Calculated risk score: {risk_score}")
            return risk_score
            
        except Exception as e:
            logger.error(f"Error calculating risk score: {str(e)}")
            return 0.5  # Default medium risk

    @function_tool
    async def get_merchant_reputation(self, merchant: str) -> Dict:
        """Get merchant reputation data"""
        try:
            # Mock implementation - would integrate with merchant reputation service
            logger.info(f"Fetching reputation for merchant {merchant}")
            
            await asyncio.sleep(0.1)  # Simulate network delay
            
            reputation_data = {
                "merchant": merchant,
                "reputation_score": 0.8,  # 0.0 to 1.0
                "total_transactions": 10000,
                "fraud_reports": 5,
                "verified": True,
                "category": "retail",
                "last_updated": datetime.utcnow().isoformat()
            }
            
            return reputation_data
            
        except Exception as e:
            logger.error(f"Error fetching merchant reputation: {str(e)}")
            return {"merchant": merchant, "reputation_score": 0.5}

    def _determine_risk_level(self, risk_score: float) -> str:
        """Determine risk level based on risk score"""
        if risk_score < 0.3:
            return "LOW"
        elif risk_score < 0.6:
            return "MEDIUM"
        elif risk_score < 0.8:
            return "HIGH"
        else:
            return "CRITICAL"

    def _identify_suspicious_patterns(self, transaction: TransactionData, anomalies: List[str]) -> List[str]:
        """Identify suspicious patterns based on anomalies"""
        patterns = []
        
        if "unusually_high_amount" in anomalies:
            patterns.append("Transaction amount significantly higher than user's typical spending")
        
        if "unusual_time" in anomalies:
            patterns.append("Transaction occurred outside normal business hours")
        
        if "new_location" in anomalies:
            patterns.append("Transaction from a new or unusual location")
        
        if "new_merchant" in anomalies:
            patterns.append("First-time transaction with this merchant")
        
        if "high_frequency" in anomalies:
            patterns.append("Unusually high number of transactions today")
        
        return patterns

    def _generate_recommendation(self, risk_level: str, suspicious_patterns: List[str]) -> str:
        """Generate recommendation based on risk level and patterns"""
        if risk_level == "LOW":
            return "Transaction appears normal. No action required."
        elif risk_level == "MEDIUM":
            return "Monitor transaction. Consider additional verification if pattern continues."
        elif risk_level == "HIGH":
            return "Flag for manual review. Consider temporary hold on account."
        else:  # CRITICAL
            return "Immediate action required. Block transaction and contact customer."

    async def run_analysis(self, user_id: str, transaction_data: Dict) -> FraudAnalysisResult:
        """Run complete fraud analysis for a transaction"""
        try:
            result = await self.analyze_transactions(user_id, transaction_data)
            return result
        except Exception as e:
            logger.error(f"Error running transaction analysis: {str(e)}")
            raise

# Factory function for creating transaction agent
def create_transaction_agent(project_id: str, region: str = "us-central1") -> TransactionAgent:
    """Create and return a configured TransactionAgent instance"""
    return TransactionAgent(project_id, region)

