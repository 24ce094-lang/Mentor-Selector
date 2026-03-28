import React from 'react';
import { Provider } from 'react-redux';
import store from './store';
import AppRoutes from './routes/AppRoutes';
import './styles/index.css';

function App() {
  const [user, setUser] = React.useState(null);

  const handleLogout = () => {
    setUser(null);
    localStorage.removeItem('token');
  };

  return (
    <Provider store={store}>
      <div className="app">
        <AppRoutes user={user} onLogout={handleLogout} />
      </div>
    </Provider>
  );
}

export default App;
