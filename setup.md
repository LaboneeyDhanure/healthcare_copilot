# Healthcare Secure Chatbot Setup Guide - Vanilla JavaScript

## 🚀 Quick Setup Instructions

### 1. Install Dependencies

```bash
# Install dependencies
npm install
```

### 2. Start the Application

```bash
# Start both frontend and backend (from root directory)
npm run dev

# Or start them separately:
# Terminal 1 - Backend
cd backend && python api.py

# Terminal 2 - Frontend  
npm start
```

### 3. Access the Application

- Frontend: http://localhost:3000
- Backend API: http://localhost:5000

## 📁 Files Created/Updated

### Vanilla JavaScript Implementation
- ✅ `frontend/public/index.html` - Main HTML file with chatbot structure
- ✅ `frontend/public/chatbot.css` - Beautiful pastel styling and animations
- ✅ `frontend/public/chatbot.js` - Complete chatbot functionality
- ✅ `frontend/src/services/apiService.js` - API integration service
- ✅ `server.js` - Express server for serving static files

### Configuration
- ✅ `package.json` - Dependencies and scripts (Express, CORS)
- ✅ `frontend/README.md` - Comprehensive documentation
- ✅ `setup.md` - This setup guide

## 🎨 Features Implemented

### ✅ Pure Vanilla JavaScript
- No React dependencies - faster loading and smaller bundle
- Object-oriented design with HealthcareChatbot class
- Direct DOM manipulation for optimal performance
- Clean, maintainable code structure

### ✅ Chat Interface
- Beautiful pastel color scheme (soft white and warm orange)
- Message bubbles with smooth slide-in animations
- Auto-scroll to latest messages
- Animated loading indicators with bouncing dots
- Timestamp display for all messages

### ✅ User Experience
- Fully responsive design (mobile, tablet, desktop)
- Keyboard shortcuts (Enter to send, Shift+Enter for new line)
- Auto-resizing textarea based on content
- Error handling with user-friendly messages
- Accessibility features (ARIA labels, keyboard navigation)

### ✅ API Integration
- Connected to backend `/api/chat` endpoint
- Proper error handling and 30-second timeouts
- Context-aware messaging for health insurance
- Loading states and user feedback
- Health check functionality

### ✅ Styling & Animations
- CSS custom properties for consistent theming
- Smooth slide-in animations for messages
- Gradient backgrounds and modern shadows
- Google Fonts (Poppins) integration
- Dark mode support based on system preferences
- High contrast mode support
- Reduced motion support for accessibility

### ✅ Advanced Features
- Service Worker support for PWA capabilities
- Global functions for external control
- Keyboard shortcuts (Ctrl/Cmd+K to clear chat, Escape to clear input)
- Health check endpoint
- Express server with CORS support
- API proxy for development

## 🧪 Testing the Chatbot

Try these example queries:

1. **Basic Recommendation:**
   "Suggest me an insurance plan for a 35-year-old with diabetes"

2. **Family Coverage:**
   "Which plan is best for a family of 4 with ₹10 lakh coverage?"

3. **Claim Settlement:**
   "Which insurer has a high claim settlement ratio?"

4. **Premium Calculation:**
   "Calculate suitable sum insured for income ₹50,000/month"

## ⌨️ Keyboard Shortcuts

- **Enter**: Send message
- **Shift+Enter**: New line in input
- **Ctrl/Cmd+K**: Clear chat
- **Escape**: Clear input field

## 🔧 Customization Options

### Colors
Edit CSS variables in `chatbot.css`:
```css
:root {
  --soft-white: #FFFFFF;
  --cream-white: #FFFEF7;
  --warm-white: #FFF8F0;
  --pastel-orange: #FFE5CC;
  --soft-orange: #FFD4A3;
  --warm-orange: #FFB366;
  --light-orange: #FFE0B3;
  --peach-orange: #FFCC99;
  --orange-accent: #FF8C42;
  --orange-dark: #E67E22;
}
```

### API Endpoint
The chatbot automatically detects the backend URL, but you can modify it in `chatbot.js`:
```javascript
this.apiUrl = 'http://your-backend-url:5000/api/chat';
```

### Global Functions
Access these functions in the browser console:
```javascript
window.healthcareChatbot.addSystemMessage("Custom message");
window.clearChat();
window.addSystemMessage("System notification");
```

## 🐛 Troubleshooting

### Common Issues:

1. **"Failed to get response"**
   - Check if backend is running on port 5000
   - Verify `/api/chat` endpoint exists
   - Check browser console for CORS errors
   - Ensure the Express server is running on port 3000

2. **Styling not loading**
   - Clear browser cache
   - Check if Google Fonts are accessible
   - Verify CSS file is loading correctly
   - Check browser console for 404 errors

3. **Mobile layout issues**
   - Test on actual devices, not just browser dev tools
   - Check viewport meta tag in index.html

4. **JavaScript errors**
   - Open browser console (F12)
   - Check for any JavaScript errors
   - Verify all files are loading correctly

## 🚀 Deployment

### Production Deployment

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Set environment variables:**
   ```bash
   export PORT=3000
   export BACKEND_URL=http://your-backend-url:5000
   ```

3. **Start the server:**
   ```bash
   npm start
   ```

### Hosting Platforms

The application can be deployed to:
- **Heroku**: Add `Procfile` with `web: node server.js`
- **Vercel**: Add `vercel.json` configuration
- **Netlify**: Deploy the `frontend/public` folder
- **AWS S3**: Upload static files to S3 bucket

## 📞 Support

For issues or questions:
1. Check the frontend README.md for detailed documentation
2. Review browser console for error messages
3. Ensure all dependencies are installed correctly
4. Verify backend API is running and accessible

## 🎉 You're Ready!

Your Healthcare Secure chatbot is now ready with:
- ✅ Pure vanilla JavaScript (no frameworks)
- ✅ Beautiful white and orange pastel UI with smooth animations
- ✅ Full responsiveness across all devices
- ✅ AI integration with Gemini API
- ✅ Production-ready Express server
- ✅ Comprehensive error handling
- ✅ Accessibility features
- ✅ PWA capabilities

The chatbot will help users find the perfect health insurance plans with a modern, fast, and beautiful interface!
