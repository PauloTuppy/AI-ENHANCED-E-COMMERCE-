# 🤖 AI-Enhanced E-Commerce Platform

## Google Cloud Hackathon 2024 - AI-Powered Online Boutique

[![Google Cloud](https://img.shields.io/badge/Google%20Cloud-4285F4?style=for-the-badge&logo=google-cloud&logoColor=white)](https://cloud.google.com/)
[![Kubernetes](https://img.shields.io/badge/kubernetes-326ce5.svg?&style=for-the-badge&logo=kubernetes&logoColor=white)](https://kubernetes.io/)
[![Gemini](https://img.shields.io/badge/Gemini%201.5%20Pro-8E75B2?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)
[![Vertex AI](https://img.shields.io/badge/Vertex%20AI-4285F4?style=for-the-badge&logo=google-cloud&logoColor=white)](https://cloud.google.com/vertex-ai)

> **Transforming e-commerce with AI-powered microservices on Google Cloud Platform**

---

## 🎯 **Project Overview**

This project enhances the official [Google Cloud Online Boutique](https://github.com/GoogleCloudPlatform/microservices-demo) with **AI-powered agents** using **Gemini 1.5 Pro** and **Vertex AI** for intelligent product recommendations and real-time fraud detection.

### **🏗️ Architecture**

```
┌─────────────────────────────────────────────────────────────┐
│                AI-Enhanced Online Boutique                 │
├─────────────────────────────────────────────────────────────┤
│  Frontend → Product Catalog → [🤖 Product Agent]           │
│                                      ↓                     │
│                               Gemini 1.5 Pro              │
│                                                            │
│  Cart → Checkout → [🔒 Transaction Agent] → Payment       │
│                           ↓                                │
│                    Vertex AI                               │
│                                                            │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              Google Cloud Services                  │   │
│  │  • GKE (Kubernetes Engine)                         │   │
│  │  • GCR (Container Registry)                        │   │
│  │  • Vertex AI Platform                              │   │
│  │  • Gemini 1.5 Pro                                  │   │
│  │  • Cloud Build                                     │   │
│  │  • Cloud Load Balancing                            │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

---

## 🚀 **AI Agents Implemented**

### 🤖 **Product Agent** (Recommendation Service)
- **Technology**: Gemini 1.5 Pro
- **Function**: Intelligent product recommendations
- **Integration**: Replaces random recommendation logic with AI-powered contextual suggestions
- **Features**:
  - Context-aware product suggestions
  - User behavior analysis
  - Complementary item recommendations
  - Seasonal and trend-based suggestions

### 🔒 **Transaction Agent** (Checkout Service)
- **Technology**: Vertex AI + Gemini 1.5 Pro
- **Function**: Real-time fraud detection
- **Integration**: Added to checkout process before payment processing
- **Features**:
  - AI-powered risk assessment
  - Transaction pattern analysis
  - Real-time fraud scoring
  - Automatic transaction blocking for high-risk orders

---

## 🛠️ **Technology Stack**

### **Google Cloud Services**
- **Google Kubernetes Engine (GKE)** - Container orchestration
- **Google Container Registry (GCR)** - Container images
- **Vertex AI** - Machine learning platform
- **Gemini 1.5 Pro** - Large language model
- **Cloud Build** - CI/CD pipeline
- **Cloud Load Balancing** - Traffic distribution

### **Application Stack**
- **Frontend**: React + Vite + TailwindCSS
- **Backend**: Go + Python microservices
- **AI/ML**: Gemini 1.5 Pro + Vertex AI
- **Infrastructure**: Kubernetes + Docker
- **Observability**: OpenTelemetry + Structured logging

---

## 📁 **Project Structure**

```
AI-ENHANCED-E-COMMERCE-/
├── online-boutique-ai-integrated/          # Main application
│   ├── src/
│   │   ├── recommendationservice/          # 🤖 Product Agent
│   │   │   ├── recommendation_server.py    # AI-enhanced recommendations
│   │   │   ├── requirements.txt            # Python dependencies
│   │   │   └── Dockerfile                  # Container definition
│   │   ├── checkoutservice/                # 🔒 Transaction Agent
│   │   │   ├── main.go                     # Enhanced checkout with fraud detection
│   │   │   ├── transaction_agent.go        # AI fraud detection logic
│   │   │   ├── go.mod                      # Go dependencies
│   │   │   └── Dockerfile                  # Container definition
│   │   └── [other microservices]/          # Original Online Boutique services
│   ├── kubernetes-manifests/               # K8s deployment files
│   └── deploy-ai-services.sh              # Deployment script
├── src/frontend/archon-frontend/           # Enhanced frontend
├── k8s/                                    # Kubernetes configurations
├── docs/                                   # Documentation
└── README-AI-ENHANCED.md                  # This file
```

---

## 🚀 **Quick Start**

### **Prerequisites**
- Google Cloud Project with billing enabled
- GKE cluster running
- `gcloud` CLI configured
- `kubectl` configured for your cluster

### **1. Clone the Repository**
```bash
git clone https://github.com/PauloTuppy/AI-ENHANCED-E-COMMERCE-.git
cd AI-ENHANCED-E-COMMERCE-
```

### **2. Set Environment Variables**
```bash
export PROJECT_ID="your-gcp-project-id"
export REGION="us-central1"
export CLUSTER_NAME="your-cluster-name"
export GEMINI_API_KEY="your-gemini-api-key"  # Optional
```

### **3. Deploy AI-Enhanced Services**
```bash
cd online-boutique-ai-integrated
chmod +x deploy-ai-services.sh
./deploy-ai-services.sh
```

### **4. Access the Application**
```bash
kubectl get service frontend-external
# Use the EXTERNAL-IP to access the application
```

---

## 🧪 **Testing AI Features**

### **1. Product Recommendations**
```bash
# Monitor AI recommendation logs
kubectl logs -l app=recommendationservice -f

# Expected logs:
# "AI generated X valid recommendations"
# "Gemini 1.5 Pro initialized successfully"
```

### **2. Fraud Detection**
```bash
# Monitor fraud detection logs
kubectl logs -l app=checkoutservice -f

# Expected logs:
# "[AI Fraud Detection] Risk Level: LOW, Score: 0.25, Approved: true"
# "AI Transaction Agent initialized successfully"
```

### **3. End-to-End Testing**
1. Browse products and observe AI-powered recommendations
2. Add items to cart and see contextual suggestions
3. Complete checkout to trigger fraud analysis
4. Monitor logs to see AI agents in action

---

## 💻 **Code Examples**

### **Product Agent Implementation**
```python
class ProductAgent:
    """AI-powered Product Recommendation Agent using Gemini 1.5 Pro"""
    
    def generate_ai_recommendations(self, user_products, available_products):
        prompt = f"""
        You are an AI shopping assistant. Based on user behavior, 
        recommend the most relevant products.
        
        User products: {user_products}
        Available products: {available_products}
        
        Return only product IDs as JSON array.
        """
        
        response = self.model.generate_content(prompt)
        return json.loads(response.text)
```

### **Transaction Agent Implementation**
```go
func (ta *TransactionAgent) AnalyzeTransaction(ctx context.Context, txData TransactionData) (*FraudAnalysis, error) {
    prompt := fmt.Sprintf(`
    You are a fraud detection specialist. Analyze this transaction:
    
    User: %s, Amount: %.2f %s, Items: %s
    
    Return risk analysis in JSON format.
    `, txData.UserID, txData.Amount, txData.Currency, txData.Items)
    
    resp, err := ta.model.GenerateContent(ctx, genai.Text(prompt))
    // Process response and return fraud analysis
}
```

---

## 📊 **Results & Achievements**

### **✅ Hackathon Compliance**
- **Built on existing Google Cloud application** ✓
- **Uses Google Cloud AI/ML services** ✓
- **Deployed on GKE** ✓
- **Functional demonstration** ✓

### **🏆 Innovations**
1. **Seamless Integration**: AI agents enhance existing services without breaking changes
2. **Intelligent Fallbacks**: System continues working even if AI services fail
3. **Real-time Processing**: Both agents provide instant responses
4. **Production Ready**: Comprehensive logging, monitoring, and error handling

---

## 🔮 **Future Roadmap**

- **Inventory Agent**: AI-powered stock management
- **Customer Service Agent**: Automated support using Gemini
- **Pricing Agent**: Dynamic pricing optimization
- **Marketing Agent**: Personalized campaign generation

---

## 🤝 **Contributing**

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 **License**

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

---

## 🙏 **Acknowledgments**

- Google Cloud Platform for providing the infrastructure and AI services
- Google Cloud Online Boutique team for the base application
- Google Cloud Hackathon organizers

---

**Built with ❤️ for Google Cloud Hackathon 2024**

*Demonstrating the power of AI integration in cloud-native applications*
