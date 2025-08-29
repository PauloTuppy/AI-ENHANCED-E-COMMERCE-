# Archon Frontend

React-based frontend for the Archon cloud-native AI platform.

## Development

```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build
```

## Docker Build

```bash
# Build the Docker image
docker build -t archon-frontend .

# Run locally
docker run -p 3737:3737 archon-frontend
```

## Features

- React 18 with modern hooks
- Vite for fast development and building
- Tailwind CSS for styling
- Framer Motion for animations
- Lucide React for icons
- Responsive design with dark mode support

## Architecture

- **Port**: 3737 (nginx)
- **Health Check**: `/health` endpoint
- **API Proxy**: `/api/*` routes to backend service
- **SPA Routing**: Client-side routing with fallback to index.html