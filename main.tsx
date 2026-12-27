import React from 'react';
import { createRoot } from 'react-dom/client';
import App from './App';
import './style.css';

class AppErrorBoundary extends React.Component<
  { children: React.ReactNode },
  { error: Error | null }
> {
  constructor(props: { children: React.ReactNode }) {
    super(props);
    this.state = { error: null };
  }

  static getDerivedStateFromError(error: Error) {
    return { error };
  }

  componentDidCatch(error: Error, info: React.ErrorInfo) {
    console.error('MarketsEasy render error:', error, info.componentStack);
  }

  render() {
    if (this.state.error) {
      return (
        <main style={{ padding: 24, fontFamily: 'Arial, sans-serif', color: '#202b3c' }}>
          <h2>MarketsEasy could not render</h2>
          <p>The app started, but React encountered a runtime error.</p>
          <pre style={{ whiteSpace: 'pre-wrap', overflowWrap: 'anywhere', background: '#fff1f1', padding: 14, borderRadius: 8 }}>
            {this.state.error.message}
          </pre>
          <p>Please share this error message to identify the exact failing component.</p>
        </main>
      );
    }
    return this.props.children;
  }
}

const rootElement = document.getElementById('root');
if (!rootElement) {
  document.body.innerHTML = '<main style="padding:24px;font-family:Arial">MarketsEasy error: missing #root element in index.html.</main>';
} else {
  createRoot(rootElement).render(
    <React.StrictMode>
      <AppErrorBoundary>
        <App />
      </AppErrorBoundary>
    </React.StrictMode>
  );
  document.getElementById('boot-status')?.remove();
}

window.addEventListener('error', (event) => {
  console.error('MarketsEasy browser error:', event.message, event.filename, event.lineno);
});
window.addEventListener('unhandledrejection', (event) => {
  console.error('MarketsEasy promise error:', event.reason);
});
