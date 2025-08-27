# Healthcare Chatbot Application

A full-stack healthcare chatbot application that allows users to upload PDF documents and ask questions about their content using AI-powered natural language processing.

## Features

- **Document Upload**: Upload PDF documents for processing and indexing
- **AI-Powered Chat**: Ask questions about uploaded documents using Google's Gemini AI
- **Vector Search**: Efficient document search using TF-IDF vectorization
- **Session Management**: Maintain separate document collections per user session
- **Real-time Interface**: Modern React frontend with real-time chat interface
- **RESTful API**: FastAPI backend with comprehensive API endpoints

## Architecture

### Backend (FastAPI)
- **Framework**: FastAPI with Python 3.8+
- **AI Integration**: Google Gemini AI for natural language processing
- **Document Processing**: PyPDF for PDF text extraction
- **Vector Search**: Scikit-learn TF-IDF for document similarity
- **Session Management**: In-memory session storage with unique session IDs

### Frontend (React)
- **Framework**: React 18 with Vite
- **Styling**: Modern CSS with responsive design
- **File Upload**: Drag-and-drop PDF upload interface
- **Chat Interface**: Real-time chat with message history
- **API Integration**: Axios for HTTP requests

## Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn package manager
- Google AI API key (for Gemini AI integration)

## Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd bottt
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Set up environment variables
export GOOGLE_API_KEY="your-google-ai-api-key-here"

# Start the backend server
uvicorn main:app --host 0.0.0.0 --port 12000 --reload
```

The backend server will be available at `http://localhost:12000`

### 3. Frontend Setup

```bash
# Navigate to frontend directory (from project root)
cd frontend

# Install Node.js dependencies
npm install

# Start the development server
npm run dev
```

The frontend will be available at `http://localhost:3000` (or the next available port)

## API Documentation

### Base URL
- Backend: `http://localhost:12000`
- Frontend: `http://localhost:3000`

### Endpoints

#### Health Check
```http
GET /health
```
Returns server status.

**Response:**
```json
{
  "status": "ok"
}
```

#### Create Session
```http
POST /session
```
Creates a new user session for document management.

**Response:**
```json
{
  "session_id": "unique-session-id"
}
```

#### Upload Document
```http
POST /upload
```
Uploads and processes a PDF document.

**Request:**
- Content-Type: `multipart/form-data`
- Body: PDF file and session_id

**Response:**
```json
{
  "message": "Document uploaded and processed successfully",
  "pages_processed": 5,
  "session_id": "session-id"
}
```

#### Query Documents
```http
POST /query
```
Ask questions about uploaded documents.

**Request:**
```json
{
  "question": "What is the main topic of the document?",
  "session_id": "session-id"
}
```

**Response:**
```json
{
  "answer": "AI-generated response based on document content",
  "session_id": "session-id"
}
```

## Usage Guide

### 1. Start the Application

1. Start the backend server (see Backend Setup)
2. Start the frontend development server (see Frontend Setup)
3. Open your browser to the frontend URL

### 2. Upload Documents

1. Click the "Choose File" button or drag and drop a PDF file
2. Wait for the upload and processing confirmation
3. The document will be indexed and ready for queries

### 3. Ask Questions

1. Type your question in the chat input field
2. Press Enter or click Send
3. The AI will analyze your question against the uploaded documents
4. Receive contextual answers based on document content

### 4. Session Management

- Each browser session maintains its own document collection
- Documents are isolated between different sessions
- Session data is maintained in memory during server runtime

## Development

### Backend Development

```bash
cd backend

# Install development dependencies
pip install -r requirements.txt

# Run with auto-reload
uvicorn main:app --host 0.0.0.0 --port 12000 --reload

# Run tests (if available)
python -m pytest
```

### Frontend Development

```bash
cd frontend

# Install dependencies
npm install

# Start development server with hot reload
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

### Environment Variables

Create a `.env` file in the backend directory:

```env
GOOGLE_API_KEY=your-google-ai-api-key-here
```

## Testing

### Automated Testing

Run the comprehensive test suite to verify all functionality:

```bash
# Ensure both servers are running, then run:
python test_application.py
```

The test suite validates:
- ✅ Backend API endpoints (health, session, upload, query)
- ✅ Frontend proxy functionality
- ✅ UI accessibility and content
- ✅ End-to-end workflow integration

### Backend Testing

The backend has been tested with the following scenarios:
- ✅ Health check endpoint
- ✅ Session creation
- ✅ PDF document upload and processing
- ✅ Document querying with AI responses
- ✅ Vector search functionality

### Frontend Testing

The frontend has been tested for:
- ✅ Server startup and accessibility
- ✅ API proxy configuration
- ✅ File upload interface
- ✅ Chat interface functionality
- ✅ Modern UI design and responsiveness

### Manual Testing

1. **Upload Test**: Upload a sample PDF document
2. **Query Test**: Ask questions about the uploaded content
3. **Session Test**: Verify session isolation between browser tabs
4. **Error Handling**: Test with invalid files and malformed requests
5. **UI Testing**: Test responsive design on different screen sizes

## Troubleshooting

### Common Issues

1. **Backend won't start**
   - Check Python version (3.8+ required)
   - Verify all dependencies are installed
   - Ensure GOOGLE_API_KEY is set

2. **Frontend won't start**
   - Check Node.js version (16+ required)
   - Run `npm install` to install dependencies
   - Check for port conflicts

3. **File upload fails**
   - Ensure file is a valid PDF
   - Check file size limits
   - Verify backend server is running

4. **AI responses are poor**
   - Verify Google AI API key is valid
   - Check document content quality
   - Ensure document was processed successfully

### Logs and Debugging

- Backend logs: Check console output from uvicorn
- Frontend logs: Check browser developer console
- Network issues: Verify API endpoints are accessible

## Production Deployment

### Backend Deployment

```bash
# Install production dependencies
pip install -r requirements.txt

# Run with production ASGI server
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Frontend Deployment

```bash
# Build for production
npm run build

# Serve static files with a web server
# (nginx, Apache, or similar)
```

### Environment Configuration

- Set appropriate CORS origins for production
- Configure secure API keys management
- Set up proper logging and monitoring
- Configure reverse proxy if needed

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review API documentation

---

**Note**: This application requires a valid Google AI API key for the Gemini AI integration. Make sure to set up your API key before running the application.