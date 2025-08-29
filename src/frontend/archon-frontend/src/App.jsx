import { useState, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { Button } from '@/components/ui/button.jsx'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Input } from '@/components/ui/input.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs.jsx'
import { Alert, AlertDescription } from '@/components/ui/alert.jsx'
import {
  Brain,
  Shield,
  TrendingUp,
  Cloud,
  Zap,
  Database,
  MessageSquare,
  BarChart3,
  ShoppingCart,
  CreditCard,
  Users,
  Settings,
  Activity,
  CheckCircle,
  AlertTriangle,
  Loader2,
  ArrowRightLeft
} from 'lucide-react'
import './App.css'

// API Configuration
const API_BASE_URL = process.env.NODE_ENV === 'production' 
  ? 'https://archon-backend' 
  : 'http://localhost:8181'

// Main App Component
function App() {
  const [activeTab, setActiveTab] = useState('dashboard')

  return (
    <div className="min-h-screen gradient-bg">
      <Navigation activeTab={activeTab} setActiveTab={setActiveTab} />

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
        >
          {/* Header */}
          <div className="mb-8">
            <h2 className="text-3xl font-bold bg-gradient-to-r from-blue-400 via-purple-400 to-cyan-400 bg-clip-text text-transparent mb-2">
              Cloud-Native AI Platform
            </h2>
            <p className="text-slate-300 dark:text-slate-400">
              Powered by Google Cloud • GKE • Vertex AI • Gemini 1.5 Pro
            </p>
          </div>

          {/* Content based on active tab */}
          {activeTab === 'dashboard' && <DashboardOverview />}
          {activeTab === 'agents' && <AgentsOverview />}
          {activeTab === 'banking' && <BankingOverview />}
          {activeTab === 'ecommerce' && <EcommerceOverview />}
          {activeTab === 'integration' && <IntegrationOverview />}
        </motion.div>
      </main>
    </div>
  )
}

// Navigation Component
function Navigation({ activeTab, setActiveTab }) {
  const navItems = [
    { id: 'dashboard', label: 'Dashboard', icon: BarChart3 },
    { id: 'agents', label: 'AI Agents', icon: Brain },
    { id: 'banking', label: 'Banking', icon: CreditCard },
    { id: 'ecommerce', label: 'E-commerce', icon: ShoppingCart },
    { id: 'integration', label: 'Bank + Boutique', icon: ArrowRightLeft },
  ]

  return (
    <nav className="gradient-card border-b border-slate-200/20 dark:border-slate-700/20">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          <div className="flex items-center space-x-4">
            <div className="flex items-center space-x-2">
              <div className="w-8 h-8 gradient-bg rounded-lg flex items-center justify-center glow-primary">
                <Cloud className="w-5 h-5 text-white" />
              </div>
              <h1 className="text-xl font-bold bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent">
                Archon
              </h1>
            </div>
          </div>

          <div className="flex space-x-1">
            {navItems.map((item) => {
              const Icon = item.icon
              return (
                <Button
                  key={item.id}
                  variant={activeTab === item.id ? "default" : "ghost"}
                  size="sm"
                  onClick={() => setActiveTab(item.id)}
                  className={`nav-tab flex items-center space-x-2 ${
                    activeTab === item.id ? 'btn-primary active' : 'hover:btn-secondary'
                  }`}
                >
                  <Icon className="w-4 h-4" />
                  <span>{item.label}</span>
                </Button>
              )
            })}
          </div>
        </div>
      </div>
    </nav>
  )
}

// Dashboard Component
function Dashboard() {
  const [systemStatus, setSystemStatus] = useState('healthy')
  const [stats, setStats] = useState({
    totalAgents: 2,
    activeConnections: 15,
    transactionsProcessed: 1247,
    fraudDetected: 3
  })

  useEffect(() => {
    // Simulate real-time updates
    const interval = setInterval(() => {
      setStats(prev => ({
        ...prev,
        activeConnections: prev.activeConnections + Math.floor(Math.random() * 3) - 1,
        transactionsProcessed: prev.transactionsProcessed + Math.floor(Math.random() * 5)
      }))
    }, 3000)

    return () => clearInterval(interval)
  }, [])

  return (
    <>
      <Navigation />
      
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
        >
          {/* Header */}
          <div className="mb-8">
            <h2 className="text-3xl font-bold bg-gradient-to-r from-blue-400 via-purple-400 to-cyan-400 bg-clip-text text-transparent mb-2">
              Cloud-Native AI Platform
            </h2>
            <p className="text-slate-300 dark:text-slate-400">
              Powered by Google Cloud • GKE • Vertex AI • Gemini 1.5 Pro
            </p>
          </div>

          {/* System Status */}
          <div className="mb-8">
            <Alert className="status-success border-0 glow-accent">
              <CheckCircle className="h-4 w-4" />
              <AlertDescription>
                All systems operational • GKE Cluster: archon-hackathon • Region: us-central1
              </AlertDescription>
            </Alert>
          </div>

          {/* Stats Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            <StatsCard
              title="AI Agents"
              value={stats.totalAgents}
              icon={Brain}
              color="blue"
              description="Active agents"
            />
            <StatsCard
              title="Connections"
              value={stats.activeConnections}
              icon={Activity}
              color="green"
              description="Real-time connections"
            />
            <StatsCard
              title="Transactions"
              value={stats.transactionsProcessed}
              icon={TrendingUp}
              color="purple"
              description="Processed today"
            />
            <StatsCard
              title="Fraud Detected"
              value={stats.fraudDetected}
              icon={Shield}
              color="red"
              description="Blocked attempts"
            />
          </div>

          {/* Main Content Tabs */}
          <Tabs value={activeTab} onValueChange={setActiveTab} className="space-y-6">
            <TabsList className="grid w-full grid-cols-4">
              <TabsTrigger value="dashboard">Overview</TabsTrigger>
              <TabsTrigger value="agents">AI Agents</TabsTrigger>
              <TabsTrigger value="banking">Banking</TabsTrigger>
              <TabsTrigger value="ecommerce">E-commerce</TabsTrigger>
            </TabsList>

            <TabsContent value="dashboard">
              <DashboardOverview />
            </TabsContent>

            <TabsContent value="agents">
              <AgentsOverview />
            </TabsContent>

            <TabsContent value="banking">
              <BankingOverview />
            </TabsContent>

            <TabsContent value="ecommerce">
              <EcommerceOverview />
            </TabsContent>
          </Tabs>
        </motion.div>
      </main>
    </>
  )
}

// Stats Card Component
function StatsCard({ title, value, icon: Icon, color, description }) {
  const colorClasses = {
    blue: 'from-blue-500 to-blue-600',
    green: 'from-green-500 to-green-600',
    purple: 'from-purple-500 to-purple-600',
    red: 'from-red-500 to-red-600'
  }

  return (
    <motion.div
      whileHover={{ scale: 1.02 }}
      transition={{ type: "spring", stiffness: 300 }}
    >
      <Card className="gradient-card relative overflow-hidden glow-primary">
        <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
          <CardTitle className="text-sm font-medium text-slate-300 dark:text-slate-400">
            {title}
          </CardTitle>
          <div className={`w-8 h-8 bg-gradient-to-r ${colorClasses[color]} rounded-lg flex items-center justify-center glow-accent`}>
            <Icon className="w-4 h-4 text-white" />
          </div>
        </CardHeader>
        <CardContent>
          <div className="text-2xl font-bold bg-gradient-to-r from-white to-slate-200 bg-clip-text text-transparent">
            {typeof value === 'number' ? value.toLocaleString() : value}
          </div>
          <p className="text-xs text-slate-400 dark:text-slate-500 mt-1">
            {description}
          </p>
        </CardContent>
      </Card>
    </motion.div>
  )
}

// Dashboard Overview Component
function DashboardOverview() {
  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center space-x-2">
            <Cloud className="w-5 h-5" />
            <span>Architecture Overview</span>
          </CardTitle>
          <CardDescription>
            Google Cloud native microservices architecture
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="flex items-center justify-between p-3 bg-slate-50 dark:bg-slate-800 rounded-lg">
            <span className="text-sm font-medium">GKE Cluster</span>
            <Badge variant="secondary">Running</Badge>
          </div>
          <div className="flex items-center justify-between p-3 bg-slate-50 dark:bg-slate-800 rounded-lg">
            <span className="text-sm font-medium">Cloud SQL</span>
            <Badge variant="secondary">Connected</Badge>
          </div>
          <div className="flex items-center justify-between p-3 bg-slate-50 dark:bg-slate-800 rounded-lg">
            <span className="text-sm font-medium">Vertex AI</span>
            <Badge variant="secondary">Active</Badge>
          </div>
          <div className="flex items-center justify-between p-3 bg-slate-50 dark:bg-slate-800 rounded-lg">
            <span className="text-sm font-medium">Pub/Sub</span>
            <Badge variant="secondary">Streaming</Badge>
          </div>
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle className="flex items-center space-x-2">
            <Zap className="w-5 h-5" />
            <span>Recent Activity</span>
          </CardTitle>
          <CardDescription>
            Latest system events and agent activities
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-3">
          <div className="flex items-start space-x-3">
            <div className="w-2 h-2 bg-green-500 rounded-full mt-2"></div>
            <div>
              <p className="text-sm font-medium">Transaction Agent analyzed 15 transactions</p>
              <p className="text-xs text-slate-500">2 minutes ago</p>
            </div>
          </div>
          <div className="flex items-start space-x-3">
            <div className="w-2 h-2 bg-blue-500 rounded-full mt-2"></div>
            <div>
              <p className="text-sm font-medium">Product Agent generated recommendations</p>
              <p className="text-xs text-slate-500">5 minutes ago</p>
            </div>
          </div>
          <div className="flex items-start space-x-3">
            <div className="w-2 h-2 bg-purple-500 rounded-full mt-2"></div>
            <div>
              <p className="text-sm font-medium">MCP Server processed 42 requests</p>
              <p className="text-xs text-slate-500">8 minutes ago</p>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}

// Agents Overview Component
function AgentsOverview() {
  const [agents] = useState([
    {
      id: 'transaction-agent',
      name: 'Transaction Agent',
      description: 'AI-powered fraud detection and transaction analysis',
      status: 'active',
      model: 'Gemini 1.5 Pro',
      requests: 1247,
      accuracy: 94.2
    },
    {
      id: 'product-agent',
      name: 'Product Agent',
      description: 'Intelligent product recommendations and e-commerce insights',
      status: 'active',
      model: 'Gemini 1.5 Pro',
      requests: 856,
      accuracy: 91.8
    }
  ])

  const [selectedAgent, setSelectedAgent] = useState(null)

  const handleViewDetails = (agent) => {
    setSelectedAgent(agent)
    // Simulate opening a modal or detailed view
    alert(`Agent Details:\n\nName: ${agent.name}\nModel: ${agent.model}\nStatus: ${agent.status}\nRequests: ${agent.requests.toLocaleString()}\nAccuracy: ${agent.accuracy}%\n\nDescription: ${agent.description}`)
  }

  return (
    <div className="space-y-6">
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {agents.map((agent) => (
          <motion.div
            key={agent.id}
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.3 }}
          >
            <Card className="h-full">
              <CardHeader>
                <div className="flex items-center justify-between">
                  <CardTitle className="flex items-center space-x-2">
                    <Brain className="w-5 h-5" />
                    <span>{agent.name}</span>
                  </CardTitle>
                  <Badge variant={agent.status === 'active' ? 'default' : 'secondary'}>
                    {agent.status}
                  </Badge>
                </div>
                <CardDescription>{agent.description}</CardDescription>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <p className="text-sm font-medium text-slate-600 dark:text-slate-300">Model</p>
                    <p className="text-lg font-semibold">{agent.model}</p>
                  </div>
                  <div>
                    <p className="text-sm font-medium text-slate-600 dark:text-slate-300">Requests</p>
                    <p className="text-lg font-semibold">{agent.requests.toLocaleString()}</p>
                  </div>
                </div>
                <div>
                  <p className="text-sm font-medium text-slate-600 dark:text-slate-300 mb-2">Accuracy</p>
                  <div className="w-full bg-slate-200 dark:bg-slate-700 rounded-full h-2">
                    <div 
                      className="bg-gradient-to-r from-green-500 to-green-600 h-2 rounded-full transition-all duration-300"
                      style={{ width: `${agent.accuracy}%` }}
                    ></div>
                  </div>
                  <p className="text-sm text-slate-500 mt-1">{agent.accuracy}%</p>
                </div>
                <Button
                  className="w-full btn-primary"
                  variant="outline"
                  onClick={() => handleViewDetails(agent)}
                >
                  View Details
                </Button>
              </CardContent>
            </Card>
          </motion.div>
        ))}
      </div>
    </div>
  )
}

// Banking Overview Component
function BankingOverview() {
  const [loading, setLoading] = useState(false)
  const [balance, setBalance] = useState(null)
  const [accountId, setAccountId] = useState('acc_001')

  const fetchBalance = async () => {
    setLoading(true)
    try {
      // Simulate API call with more realistic data
      await new Promise(resolve => setTimeout(resolve, 1500))
      const randomBalance = Math.random() * 5000 + 1000
      setBalance({
        balance: randomBalance,
        currency: 'USD',
        available_balance: randomBalance * 0.9,
        account_type: 'Checking',
        last_transaction: new Date().toISOString(),
        transactions_today: Math.floor(Math.random() * 10) + 1
      })

      // Show success message
      alert(`✅ Balance Retrieved Successfully!\n\nAccount: ${accountId}\nBalance: $${randomBalance.toFixed(2)}\nAvailable: $${(randomBalance * 0.9).toFixed(2)}\nTransactions Today: ${Math.floor(Math.random() * 10) + 1}`)

    } catch (error) {
      console.error('Error fetching balance:', error)
      alert('❌ Error fetching balance. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="space-y-6">
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center space-x-2">
            <CreditCard className="w-5 h-5" />
            <span>Bank of Anthos Integration</span>
          </CardTitle>
          <CardDescription>
            Real-time banking data and fraud detection
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="flex space-x-2">
            <Input
              placeholder="Account ID"
              value={accountId}
              onChange={(e) => setAccountId(e.target.value)}
              className="flex-1"
            />
            <Button onClick={fetchBalance} disabled={loading} className="btn-primary">
              {loading ? <Loader2 className="w-4 h-4 animate-spin" /> : 'Get Balance'}
            </Button>
          </div>
          
          {balance && (
            <motion.div
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              className="p-4 bg-green-50 dark:bg-green-900/20 rounded-lg border border-green-200 dark:border-green-800"
            >
              <h4 className="font-semibold text-green-800 dark:text-green-200 mb-2">Account Balance</h4>
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <p className="text-sm text-green-600 dark:text-green-300">Total Balance</p>
                  <p className="text-2xl font-bold text-green-800 dark:text-green-200">
                    ${balance.balance.toFixed(2)}
                  </p>
                </div>
                <div>
                  <p className="text-sm text-green-600 dark:text-green-300">Available</p>
                  <p className="text-2xl font-bold text-green-800 dark:text-green-200">
                    ${balance.available_balance.toFixed(2)}
                  </p>
                </div>
              </div>
            </motion.div>
          )}
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle className="flex items-center space-x-2">
            <Shield className="w-5 h-5" />
            <span>Fraud Detection</span>
          </CardTitle>
          <CardDescription>
            AI-powered transaction monitoring
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-3">
            <div className="flex items-center justify-between p-3 status-error rounded-lg">
              <div className="flex items-center space-x-2">
                <AlertTriangle className="w-4 h-4" />
                <span className="text-sm font-medium">High Risk Transaction</span>
              </div>
              <Badge variant="destructive">BLOCKED</Badge>
            </div>
            <div className="flex items-center justify-between p-3 status-warning rounded-lg">
              <div className="flex items-center space-x-2">
                <AlertTriangle className="w-4 h-4" />
                <span className="text-sm font-medium">Medium Risk Transaction</span>
              </div>
              <Badge variant="secondary">REVIEW</Badge>
            </div>
            <div className="flex items-center justify-between p-3 status-success rounded-lg">
              <div className="flex items-center space-x-2">
                <CheckCircle className="w-4 h-4" />
                <span className="text-sm font-medium">Normal Transaction</span>
              </div>
              <Badge variant="secondary">APPROVED</Badge>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}

// E-commerce Overview Component
function EcommerceOverview() {
  const [recommendations, setRecommendations] = useState([])
  const [loading, setLoading] = useState(false)
  const [userId, setUserId] = useState('user_123')
  const [storeFinancials, setStoreFinancials] = useState(null)
  const [loadingFinancials, setLoadingFinancials] = useState(false)

  const fetchRecommendations = async () => {
    setLoading(true)
    try {
      // Simulate API call with more dynamic data
      await new Promise(resolve => setTimeout(resolve, 1500))

      const productCategories = [
        { name: 'Premium Headphones', price: 199.99, category: 'Electronics', confidence: 0.92 },
        { name: 'Wireless Mouse', price: 79.99, category: 'Accessories', confidence: 0.88 },
        { name: 'Mechanical Keyboard', price: 149.99, category: 'Peripherals', confidence: 0.85 },
        { name: 'Gaming Monitor', price: 299.99, category: 'Displays', confidence: 0.90 },
        { name: 'USB-C Hub', price: 49.99, category: 'Accessories', confidence: 0.82 }
      ]

      // Randomly select 3-4 products
      const shuffled = productCategories.sort(() => 0.5 - Math.random())
      const selected = shuffled.slice(0, Math.floor(Math.random() * 2) + 3)

      setRecommendations(selected.map((product, index) => ({
        ...product,
        id: index + 1,
        confidence: Math.random() * 0.2 + 0.8 // Random confidence between 0.8-1.0
      })))

      // Show success message
      alert(`🛍️ Recommendations Generated!\n\nUser: ${userId}\nProducts Found: ${selected.length}\nAI Confidence: ${(selected.reduce((acc, p) => acc + p.confidence, 0) / selected.length * 100).toFixed(1)}%\n\nRecommendations based on user behavior and preferences.`)

    } catch (error) {
      console.error('Error fetching recommendations:', error)
      alert('❌ Error fetching recommendations. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const fetchStoreFinancials = async () => {
    setLoadingFinancials(true)
    try {
      // Simulate Bank of Anthos integration for store financial control
      await new Promise(resolve => setTimeout(resolve, 2000))

      const mockFinancials = {
        store_account: 'boutique_main_001',
        total_revenue: Math.random() * 50000 + 25000,
        daily_sales: Math.random() * 5000 + 2000,
        pending_transactions: Math.floor(Math.random() * 50) + 10,
        cash_flow: {
          inbound: Math.random() * 8000 + 3000,
          outbound: Math.random() * 3000 + 1000
        },
        ai_insights: [
          'Peak sales hours: 2-4 PM and 7-9 PM',
          'Electronics category showing 15% growth',
          'Recommended inventory restock for accessories',
          'Customer retention rate: 78%'
        ],
        risk_analysis: {
          fraud_score: Math.random() * 0.1 + 0.02,
          payment_failures: Math.floor(Math.random() * 5) + 1,
          chargeback_rate: Math.random() * 0.02 + 0.005
        }
      }

      setStoreFinancials(mockFinancials)

      // Show detailed financial summary
      alert(`💰 Store Financial Control (Bank of Anthos Integration)\n\nStore Account: ${mockFinancials.store_account}\nTotal Revenue: $${mockFinancials.total_revenue.toFixed(2)}\nDaily Sales: $${mockFinancials.daily_sales.toFixed(2)}\nPending Transactions: ${mockFinancials.pending_transactions}\n\nCash Flow:\n• Inbound: $${mockFinancials.cash_flow.inbound.toFixed(2)}\n• Outbound: $${mockFinancials.cash_flow.outbound.toFixed(2)}\n\nAI Insights:\n${mockFinancials.ai_insights.map(insight => `• ${insight}`).join('\n')}\n\nRisk Analysis:\n• Fraud Score: ${(mockFinancials.risk_analysis.fraud_score * 100).toFixed(2)}%\n• Payment Failures: ${mockFinancials.risk_analysis.payment_failures}\n• Chargeback Rate: ${(mockFinancials.risk_analysis.chargeback_rate * 100).toFixed(3)}%`)

    } catch (error) {
      console.error('Error fetching store financials:', error)
      alert('❌ Error fetching store financials. Please try again.')
    } finally {
      setLoadingFinancials(false)
    }
  }

  return (
    <div className="space-y-6">
      {/* Store Financial Control Card */}
      <Card className="gradient-card glow-primary">
        <CardHeader>
          <CardTitle className="flex items-center space-x-2">
            <CreditCard className="w-5 h-5" />
            <span className="bg-gradient-to-r from-green-400 to-blue-400 bg-clip-text text-transparent">
              Store Financial Control (Bank of Anthos)
            </span>
          </CardTitle>
          <CardDescription>
            Real-time financial monitoring and AI insights for Online Boutique
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="flex space-x-2">
            <Input
              placeholder="Store Account ID"
              value="boutique_main_001"
              disabled
              className="flex-1"
            />
            <Button onClick={fetchStoreFinancials} disabled={loadingFinancials} className="btn-primary">
              {loadingFinancials ? <Loader2 className="w-4 h-4 animate-spin" /> : 'Get Financial Control'}
            </Button>
          </div>

          {storeFinancials && (
            <motion.div
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              className="grid grid-cols-1 md:grid-cols-3 gap-4"
            >
              <div className="status-success p-4 rounded-lg">
                <h4 className="font-semibold mb-2">Revenue</h4>
                <p className="text-2xl font-bold">${storeFinancials.total_revenue?.toFixed(2)}</p>
                <p className="text-sm opacity-75">Total Revenue</p>
              </div>
              <div className="status-info p-4 rounded-lg">
                <h4 className="font-semibold mb-2">Daily Sales</h4>
                <p className="text-2xl font-bold">${storeFinancials.daily_sales?.toFixed(2)}</p>
                <p className="text-sm opacity-75">Today's Sales</p>
              </div>
              <div className="status-warning p-4 rounded-lg">
                <h4 className="font-semibold mb-2">Pending</h4>
                <p className="text-2xl font-bold">{storeFinancials.pending_transactions}</p>
                <p className="text-sm opacity-75">Transactions</p>
              </div>
            </motion.div>
          )}
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle className="flex items-center space-x-2">
            <ShoppingCart className="w-5 h-5" />
            <span>Online Boutique Integration</span>
          </CardTitle>
          <CardDescription>
            AI-powered product recommendations and insights
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="flex space-x-2">
            <Input
              placeholder="User ID"
              value={userId}
              onChange={(e) => setUserId(e.target.value)}
              className="flex-1"
            />
            <Button onClick={fetchRecommendations} disabled={loading} className="btn-secondary">
              {loading ? <Loader2 className="w-4 h-4 animate-spin" /> : 'Get Recommendations'}
            </Button>
          </div>
          
          {recommendations.length > 0 && (
            <motion.div
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              className="space-y-3"
            >
              <h4 className="font-semibold text-slate-800 dark:text-slate-200">Recommended Products</h4>
              {recommendations.map((product) => (
                <div key={product.id} className="flex items-center justify-between p-3 bg-blue-50 dark:bg-blue-900/20 rounded-lg border border-blue-200 dark:border-blue-800">
                  <div>
                    <p className="font-medium text-blue-800 dark:text-blue-200">{product.name}</p>
                    <p className="text-sm text-blue-600 dark:text-blue-300">${product.price}</p>
                  </div>
                  <div className="text-right">
                    <Badge variant="secondary">{Math.round(product.confidence * 100)}% match</Badge>
                  </div>
                </div>
              ))}
            </motion.div>
          )}
        </CardContent>
      </Card>
    </div>
  )
}



// Integration Overview Component - Bank of Anthos + Online Boutique
function IntegrationOverview() {
  const [integrationData, setIntegrationData] = useState(null)
  const [loading, setLoading] = useState(false)
  const [storeId, setStoreId] = useState('boutique_store_001')

  const fetchIntegrationData = async () => {
    setLoading(true)
    try {
      // Simulate comprehensive integration between Bank of Anthos and Online Boutique
      await new Promise(resolve => setTimeout(resolve, 2500))

      const mockData = {
        store_info: {
          store_id: storeId,
          store_name: 'Online Boutique',
          bank_account: 'anthos_merchant_001',
          integration_status: 'active'
        },
        financial_overview: {
          total_revenue: Math.random() * 100000 + 50000,
          daily_sales: Math.random() * 8000 + 3000,
          pending_settlements: Math.random() * 5000 + 1000,
          payment_success_rate: 0.96 + Math.random() * 0.03,
          average_transaction: Math.random() * 100 + 50
        },
        ai_insights: {
          sales_prediction: 'Expected 12% increase in next 7 days',
          peak_hours: ['2:00 PM - 4:00 PM', '7:00 PM - 9:00 PM'],
          top_categories: ['Electronics', 'Accessories', 'Home & Garden'],
          customer_behavior: 'Mobile purchases increased 23% this week',
          fraud_prevention: '99.7% fraud detection accuracy'
        },
        real_time_metrics: {
          active_sessions: Math.floor(Math.random() * 200) + 50,
          cart_abandonment_rate: 0.15 + Math.random() * 0.1,
          conversion_rate: 0.03 + Math.random() * 0.02,
          payment_processing_time: '1.2s average',
          inventory_alerts: Math.floor(Math.random() * 5) + 1
        },
        microservices_status: {
          frontend: 'healthy',
          cartservice: 'healthy',
          productcatalogservice: 'healthy',
          currencyservice: 'healthy',
          paymentservice: 'healthy',
          shippingservice: 'healthy',
          emailservice: 'healthy',
          checkoutservice: 'healthy',
          recommendationservice: 'healthy',
          adservice: 'healthy',
          bank_integration: 'healthy'
        }
      }

      setIntegrationData(mockData)

      // Show comprehensive integration summary
      alert(`🏪 Bank of Anthos + Online Boutique Integration\n\n🏦 Financial Overview:\n• Total Revenue: $${mockData.financial_overview.total_revenue.toFixed(2)}\n• Daily Sales: $${mockData.financial_overview.daily_sales.toFixed(2)}\n• Payment Success Rate: ${(mockData.financial_overview.payment_success_rate * 100).toFixed(1)}%\n\n🤖 AI Insights:\n• ${mockData.ai_insights.sales_prediction}\n• ${mockData.ai_insights.customer_behavior}\n• ${mockData.ai_insights.fraud_prevention}\n\n📊 Real-time Metrics:\n• Active Sessions: ${mockData.real_time_metrics.active_sessions}\n• Conversion Rate: ${(mockData.real_time_metrics.conversion_rate * 100).toFixed(2)}%\n• Processing Time: ${mockData.real_time_metrics.payment_processing_time}\n\n✅ All 11 microservices operational`)

    } catch (error) {
      console.error('Error fetching integration data:', error)
      alert('❌ Error fetching integration data. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="space-y-6">
      {/* Integration Header */}
      <Card className="gradient-card glow-primary">
        <CardHeader>
          <CardTitle className="flex items-center space-x-2">
            <ArrowRightLeft className="w-5 h-5" />
            <span className="bg-gradient-to-r from-green-400 via-blue-400 to-purple-400 bg-clip-text text-transparent">
              Bank of Anthos ↔ Online Boutique Integration
            </span>
          </CardTitle>
          <CardDescription>
            Real-time financial control and AI-powered insights for microservices e-commerce platform
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="flex space-x-2">
            <Input
              placeholder="Store ID"
              value={storeId}
              onChange={(e) => setStoreId(e.target.value)}
              className="flex-1"
            />
            <Button onClick={fetchIntegrationData} disabled={loading} className="btn-primary">
              {loading ? <Loader2 className="w-4 h-4 animate-spin" /> : 'Sync Integration Data'}
            </Button>
          </div>
        </CardContent>
      </Card>

      {integrationData && (
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="space-y-6"
        >
          {/* Financial Overview */}
          <Card className="gradient-card">
            <CardHeader>
              <CardTitle className="flex items-center space-x-2">
                <DollarSign className="w-5 h-5" />
                <span>Financial Overview (Bank of Anthos)</span>
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-5 gap-4">
                <div className="status-success p-4 rounded-lg">
                  <h4 className="font-semibold mb-2">Total Revenue</h4>
                  <p className="text-2xl font-bold">${integrationData.financial_overview.total_revenue.toFixed(2)}</p>
                </div>
                <div className="status-info p-4 rounded-lg">
                  <h4 className="font-semibold mb-2">Daily Sales</h4>
                  <p className="text-2xl font-bold">${integrationData.financial_overview.daily_sales.toFixed(2)}</p>
                </div>
                <div className="status-warning p-4 rounded-lg">
                  <h4 className="font-semibold mb-2">Pending</h4>
                  <p className="text-2xl font-bold">${integrationData.financial_overview.pending_settlements.toFixed(2)}</p>
                </div>
                <div className="status-success p-4 rounded-lg">
                  <h4 className="font-semibold mb-2">Success Rate</h4>
                  <p className="text-2xl font-bold">{(integrationData.financial_overview.payment_success_rate * 100).toFixed(1)}%</p>
                </div>
                <div className="status-info p-4 rounded-lg">
                  <h4 className="font-semibold mb-2">Avg Transaction</h4>
                  <p className="text-2xl font-bold">${integrationData.financial_overview.average_transaction.toFixed(2)}</p>
                </div>
              </div>
            </CardContent>
          </Card>

          {/* AI Insights */}
          <Card className="gradient-card">
            <CardHeader>
              <CardTitle className="flex items-center space-x-2">
                <Brain className="w-5 h-5" />
                <span>AI-Powered Business Insights</span>
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="space-y-3">
                  <div className="status-info p-3 rounded-lg">
                    <h5 className="font-medium">Sales Prediction</h5>
                    <p className="text-sm">{integrationData.ai_insights.sales_prediction}</p>
                  </div>
                  <div className="status-success p-3 rounded-lg">
                    <h5 className="font-medium">Customer Behavior</h5>
                    <p className="text-sm">{integrationData.ai_insights.customer_behavior}</p>
                  </div>
                </div>
                <div className="space-y-3">
                  <div className="status-warning p-3 rounded-lg">
                    <h5 className="font-medium">Peak Hours</h5>
                    <p className="text-sm">{integrationData.ai_insights.peak_hours.join(', ')}</p>
                  </div>
                  <div className="status-success p-3 rounded-lg">
                    <h5 className="font-medium">Fraud Prevention</h5>
                    <p className="text-sm">{integrationData.ai_insights.fraud_prevention}</p>
                  </div>
                </div>
              </div>
            </CardContent>
          </Card>

          {/* Microservices Status */}
          <Card className="gradient-card">
            <CardHeader>
              <CardTitle className="flex items-center space-x-2">
                <Activity className="w-5 h-5" />
                <span>Microservices Health (Online Boutique)</span>
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-6 gap-3">
                {Object.entries(integrationData.microservices_status).map(([service, status]) => (
                  <div key={service} className={`p-3 rounded-lg ${status === 'healthy' ? 'status-success' : 'status-error'}`}>
                    <h6 className="font-medium text-sm">{service}</h6>
                    <p className="text-xs">{status}</p>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        </motion.div>
      )}
    </div>
  )
}

export default App

