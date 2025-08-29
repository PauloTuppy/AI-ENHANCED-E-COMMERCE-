"""
Product Agent for Online Boutique Integration
Uses Google ADK (Agent Development Kit) for AI agent functionality
"""

import asyncio
import logging
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from datetime import datetime, timedelta

from google.cloud import aiplatform
from google.adk.agents import Agent
from google.adk.tools import function_tool

logger = logging.getLogger(__name__)

@dataclass
class ProductData:
    """Product data structure"""
    product_id: str
    name: str
    description: str
    price: float
    currency: str
    category: str
    brand: Optional[str] = None
    image_url: Optional[str] = None
    availability: bool = True
    rating: Optional[float] = None
    review_count: Optional[int] = None

@dataclass
class UserPreferences:
    """User preferences data structure"""
    user_id: str
    preferred_categories: List[str]
    price_range: Tuple[float, float]
    preferred_brands: List[str]
    size_preferences: Dict[str, str]
    color_preferences: List[str]
    style_preferences: List[str]

@dataclass
class RecommendationResult:
    """Product recommendation result structure"""
    product_id: str
    product_name: str
    recommendation_score: float
    reasons: List[str]
    confidence: float
    personalization_factors: List[str]

class ProductAgent:
    """AI Agent for product recommendations and e-commerce intelligence"""
    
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
                self.get_products,
                self.get_user_preferences,
                self.analyze_purchase_history,
                self.generate_recommendations,
                self.analyze_product_images,
                self.get_trending_products,
                self.calculate_similarity_score
            ],
            instruction="""
            You are an intelligent e-commerce assistant specialized in product recommendations and customer insights.
            
            Your capabilities include:
            1. Analyzing customer purchase history and preferences
            2. Generating personalized product recommendations
            3. Understanding product features and customer needs
            4. Identifying trending products and market patterns
            5. Analyzing product images for visual similarity
            
            Always provide personalized, relevant recommendations with clear explanations.
            Consider factors like price, style, brand preferences, and purchase history.
            """
        )
        
        logger.info(f"ProductAgent initialized for project {project_id}")

    @function_tool
    async def get_products(self, category: Optional[str] = None, limit: int = 50) -> List[ProductData]:
        """Get products from Online Boutique"""
        try:
            logger.info(f"Fetching products for category: {category}")
            
            # Mock implementation - would integrate with actual Online Boutique API
            await asyncio.sleep(0.2)  # Simulate network delay
            
            # Generate mock product data
            products = []
            categories = ["clothing", "shoes", "accessories", "home", "electronics"] if not category else [category]
            
            for i in range(min(limit, 20)):  # Mock up to 20 products
                product = ProductData(
                    product_id=f"prod_{i:04d}",
                    name=f"Product {i} - {categories[i % len(categories)].title()}",
                    description=f"High-quality {categories[i % len(categories)]} item with premium features",
                    price=29.99 + (i * 15.0),
                    currency="USD",
                    category=categories[i % len(categories)],
                    brand=f"Brand_{i % 5}",
                    image_url=f"https://example.com/images/product_{i}.jpg",
                    availability=True,
                    rating=4.0 + (i % 10) * 0.1,
                    review_count=100 + (i * 25)
                )
                products.append(product)
            
            logger.info(f"Retrieved {len(products)} products")
            return products
            
        except Exception as e:
            logger.error(f"Error fetching products: {str(e)}")
            raise

    @function_tool
    async def get_user_preferences(self, user_id: str) -> UserPreferences:
        """Get user preferences and profile data"""
        try:
            logger.info(f"Fetching preferences for user {user_id}")
            
            # Mock implementation - would integrate with actual user profile service
            await asyncio.sleep(0.1)  # Simulate network delay
            
            preferences = UserPreferences(
                user_id=user_id,
                preferred_categories=["clothing", "shoes"],
                price_range=(25.0, 200.0),
                preferred_brands=["Brand_1", "Brand_3"],
                size_preferences={"clothing": "M", "shoes": "9"},
                color_preferences=["blue", "black", "white"],
                style_preferences=["casual", "modern"]
            )
            
            return preferences
            
        except Exception as e:
            logger.error(f"Error fetching user preferences: {str(e)}")
            raise

    @function_tool
    async def analyze_purchase_history(self, user_id: str, days: int = 90) -> Dict:
        """Analyze user's purchase history for patterns"""
        try:
            logger.info(f"Analyzing purchase history for user {user_id} (last {days} days)")
            
            # Mock implementation - would integrate with actual purchase history
            await asyncio.sleep(0.2)  # Simulate network delay
            
            analysis = {
                "user_id": user_id,
                "total_purchases": 15,
                "total_spent": 750.50,
                "average_order_value": 50.03,
                "most_purchased_category": "clothing",
                "favorite_brands": ["Brand_1", "Brand_2"],
                "seasonal_patterns": {
                    "spring": ["light_clothing", "shoes"],
                    "summer": ["swimwear", "sandals"],
                    "fall": ["jackets", "boots"],
                    "winter": ["coats", "warm_accessories"]
                },
                "price_sensitivity": "medium",
                "brand_loyalty": 0.7,
                "category_distribution": {
                    "clothing": 0.6,
                    "shoes": 0.2,
                    "accessories": 0.15,
                    "home": 0.05
                }
            }
            
            return analysis
            
        except Exception as e:
            logger.error(f"Error analyzing purchase history: {str(e)}")
            return {}

    @function_tool
    async def generate_recommendations(self, user_id: str, context: Dict) -> List[RecommendationResult]:
        """Generate personalized product recommendations"""
        try:
            logger.info(f"Generating recommendations for user {user_id}")
            
            # Get user data
            preferences = await self.get_user_preferences(user_id)
            purchase_history = await self.analyze_purchase_history(user_id)
            
            # Get available products
            products = await self.get_products(limit=100)
            
            # Filter products based on preferences
            filtered_products = self._filter_products_by_preferences(products, preferences)
            
            # Calculate recommendation scores
            recommendations = []
            for product in filtered_products[:10]:  # Top 10 recommendations
                score = await self.calculate_similarity_score(product, preferences, purchase_history)
                
                reasons = self._generate_recommendation_reasons(product, preferences, purchase_history)
                personalization_factors = self._identify_personalization_factors(product, preferences)
                
                recommendation = RecommendationResult(
                    product_id=product.product_id,
                    product_name=product.name,
                    recommendation_score=score,
                    reasons=reasons,
                    confidence=0.8 + (score * 0.2),  # Scale confidence with score
                    personalization_factors=personalization_factors
                )
                recommendations.append(recommendation)
            
            # Sort by recommendation score
            recommendations.sort(key=lambda x: x.recommendation_score, reverse=True)
            
            logger.info(f"Generated {len(recommendations)} recommendations")
            return recommendations[:5]  # Return top 5
            
        except Exception as e:
            logger.error(f"Error generating recommendations: {str(e)}")
            raise

    @function_tool
    async def analyze_product_images(self, product_id: str) -> Dict:
        """Analyze product images for visual features and similarity"""
        try:
            logger.info(f"Analyzing images for product {product_id}")
            
            # Mock implementation - would use Vertex AI Vision API
            await asyncio.sleep(0.3)  # Simulate image processing delay
            
            analysis = {
                "product_id": product_id,
                "dominant_colors": ["blue", "white", "gray"],
                "style_tags": ["casual", "modern", "minimalist"],
                "material_detected": ["cotton", "denim"],
                "pattern_type": "solid",
                "visual_similarity_products": [f"prod_{i:04d}" for i in range(3)],
                "quality_score": 0.85,
                "image_features": {
                    "brightness": 0.7,
                    "contrast": 0.6,
                    "saturation": 0.5
                }
            }
            
            return analysis
            
        except Exception as e:
            logger.error(f"Error analyzing product images: {str(e)}")
            return {}

    @function_tool
    async def get_trending_products(self, category: Optional[str] = None, timeframe: str = "week") -> List[Dict]:
        """Get trending products based on sales and engagement data"""
        try:
            logger.info(f"Fetching trending products for category: {category}, timeframe: {timeframe}")
            
            # Mock implementation - would integrate with analytics service
            await asyncio.sleep(0.2)  # Simulate network delay
            
            trending_products = []
            for i in range(10):
                product = {
                    "product_id": f"trend_{i:04d}",
                    "name": f"Trending Product {i}",
                    "category": category or "clothing",
                    "trend_score": 0.9 - (i * 0.05),
                    "sales_velocity": 150 - (i * 10),
                    "engagement_rate": 0.8 - (i * 0.03),
                    "price": 45.99 + (i * 20.0),
                    "reason": f"Popular due to seasonal demand and social media influence"
                }
                trending_products.append(product)
            
            return trending_products
            
        except Exception as e:
            logger.error(f"Error fetching trending products: {str(e)}")
            return []

    @function_tool
    async def calculate_similarity_score(self, product: ProductData, preferences: UserPreferences, history: Dict) -> float:
        """Calculate similarity score between product and user preferences"""
        try:
            score = 0.0
            
            # Category preference score
            if product.category in preferences.preferred_categories:
                score += 0.3
            
            # Price range score
            if preferences.price_range[0] <= product.price <= preferences.price_range[1]:
                score += 0.25
            else:
                # Penalize if outside price range
                price_diff = min(
                    abs(product.price - preferences.price_range[0]),
                    abs(product.price - preferences.price_range[1])
                )
                score += max(0, 0.25 - (price_diff / 100))
            
            # Brand preference score
            if product.brand in preferences.preferred_brands:
                score += 0.2
            
            # Rating score
            if product.rating:
                score += (product.rating / 5.0) * 0.15
            
            # Purchase history alignment
            category_affinity = history.get("category_distribution", {}).get(product.category, 0)
            score += category_affinity * 0.1
            
            # Normalize score to 0-1 range
            score = min(score, 1.0)
            
            return score
            
        except Exception as e:
            logger.error(f"Error calculating similarity score: {str(e)}")
            return 0.5  # Default medium score

    def _filter_products_by_preferences(self, products: List[ProductData], preferences: UserPreferences) -> List[ProductData]:
        """Filter products based on user preferences"""
        filtered = []
        
        for product in products:
            # Check availability
            if not product.availability:
                continue
            
            # Check price range (with some flexibility)
            price_min = preferences.price_range[0] * 0.8  # 20% below minimum
            price_max = preferences.price_range[1] * 1.2  # 20% above maximum
            
            if price_min <= product.price <= price_max:
                filtered.append(product)
        
        return filtered

    def _generate_recommendation_reasons(self, product: ProductData, preferences: UserPreferences, history: Dict) -> List[str]:
        """Generate reasons for recommending a product"""
        reasons = []
        
        if product.category in preferences.preferred_categories:
            reasons.append(f"Matches your interest in {product.category}")
        
        if product.brand in preferences.preferred_brands:
            reasons.append(f"From your preferred brand: {product.brand}")
        
        if preferences.price_range[0] <= product.price <= preferences.price_range[1]:
            reasons.append("Within your preferred price range")
        
        if product.rating and product.rating >= 4.0:
            reasons.append(f"Highly rated ({product.rating}/5.0 stars)")
        
        category_purchases = history.get("category_distribution", {}).get(product.category, 0)
        if category_purchases > 0.3:
            reasons.append(f"Based on your frequent {product.category} purchases")
        
        return reasons

    def _identify_personalization_factors(self, product: ProductData, preferences: UserPreferences) -> List[str]:
        """Identify personalization factors used in recommendation"""
        factors = []
        
        if product.category in preferences.preferred_categories:
            factors.append("category_preference")
        
        if product.brand in preferences.preferred_brands:
            factors.append("brand_preference")
        
        if preferences.price_range[0] <= product.price <= preferences.price_range[1]:
            factors.append("price_preference")
        
        factors.append("purchase_history")
        factors.append("rating_score")
        
        return factors

    async def run_recommendation_analysis(self, user_id: str, context: Dict) -> List[RecommendationResult]:
        """Run complete product recommendation analysis"""
        try:
            recommendations = await self.generate_recommendations(user_id, context)
            return recommendations
        except Exception as e:
            logger.error(f"Error running recommendation analysis: {str(e)}")
            raise

# Factory function for creating product agent
def create_product_agent(project_id: str, region: str = "us-central1") -> ProductAgent:
    """Create and return a configured ProductAgent instance"""
    return ProductAgent(project_id, region)

